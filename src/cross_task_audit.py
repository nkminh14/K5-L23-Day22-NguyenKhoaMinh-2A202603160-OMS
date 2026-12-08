"""Bonus QC helper: cross-task OMS <-> Pose17 & dark-cabin luminance auditor."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image

from oms_lab.normalize import load_manifest_by_name, normalize_xml
from oms_lab.qc import pose_scope


DARK_LUMA_THRESHOLD = 20.0


def mean_luma(image_path: Path) -> float:
    """Compute ITU-R BT.601 mean luminance (0..255) for an RGB image."""
    arr = np.asarray(Image.open(image_path).convert("RGB"), dtype=np.float32)
    luma = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
    return float(luma.mean())


def audit_cross_task(
    oms_xml: Path,
    pose_xml: Path,
    manifest_path: Path,
    images_dir: Path | None = None,
    dark_threshold: float = DARK_LUMA_THRESHOLD,
) -> dict:
    """Audit person<->pose seat coverage, child<->child_seat pairing, and dark images."""
    manifest = load_manifest_by_name(manifest_path)
    pose_manifest = {k: v for k, v in manifest.items() if v.get("pose_required") is True}

    oms_data = normalize_xml(oms_xml, manifest)
    pose_data = normalize_xml(pose_xml, pose_manifest)

    uid_to_name = {row["image_uid"]: row["file_name"] for row in manifest.values()}
    person_by_img_seat: dict[tuple[str, str], list[dict]] = {}
    child_seats: set[tuple[str, str]] = set()
    boxes_per_image: dict[str, int] = {name: 0 for name in manifest}

    for box in oms_data["boxes"]:
        fname = uid_to_name.get(box["image_uid"], box["image_uid"])
        boxes_per_image[fname] = boxes_per_image.get(fname, 0) + 1
        seat = box.get("seat") or ""
        if box["label"] == "person":
            person_by_img_seat.setdefault((fname, seat), []).append(box)
        elif box["label"] == "child_seat":
            child_seats.add((fname, seat))

    pose_by_img_seat: dict[tuple[str, str], list[dict]] = {}
    for sk in pose_data["poses"]:
        fname = uid_to_name.get(sk["image_uid"], sk["image_uid"])
        seat = sk.get("seat") or ""
        sk["scope"] = pose_scope(sk["points"])
        pose_by_img_seat.setdefault((fname, seat), []).append(sk)

    findings = []

    # 1. Check pose_required person boxes without skeleton (needs manual scope justification)
    for fname in sorted(pose_manifest):
        seats_with_person = {seat for (img, seat) in person_by_img_seat if img == fname}
        seats_with_pose = {seat for (img, seat) in pose_by_img_seat if img == fname}
        for seat in sorted(seats_with_person - seats_with_pose):
            findings.append({
                "code": "A_POSE_MISSING_NEEDS_SCOPE_NOTE",
                "file_name": fname,
                "seat": seat,
                "detail": f"person at {seat} in pose_required image has no skeleton; verify OUT_OF_SCOPE (<6 visible points)",
            })
        for seat in sorted(seats_with_pose - seats_with_person):
            findings.append({
                "code": "A_ORPHAN_SKELETON",
                "file_name": fname,
                "seat": seat,
                "detail": f"skeleton at {seat} has no matching person box in OMS XML",
            })

    # 2. Check child person boxes without a child_seat on the same seat (or vice-versa info)
    for (fname, seat), persons in sorted(person_by_img_seat.items()):
        for p in persons:
            if p.get("age") == "child" and (fname, seat) not in child_seats:
                findings.append({
                    "code": "A_CHILD_WITHOUT_SEAT_BOX",
                    "file_name": fname,
                    "seat": seat,
                    "detail": "child person has no child_seat box on the same seat (verify if lap/booster missing)",
                })

    # 3. Check dark cabin images that deserve brightness-enhanced visual review
    dark_images = []
    if images_dir is not None and images_dir.is_dir():
        for fname in sorted(manifest):
            img_path = images_dir / fname
            if img_path.is_file():
                luma = round(mean_luma(img_path), 2)
                if luma < dark_threshold:
                    dark_images.append({"file_name": fname, "mean_luma": luma, "n_boxes": boxes_per_image.get(fname, 0)})

    return {
        "n_work_images": len(manifest),
        "n_pose_images": len(pose_manifest),
        "n_oms_boxes": len(oms_data["boxes"]),
        "n_pose_skeletons": len(pose_data["poses"]),
        "n_findings": len(findings),
        "findings": findings,
        "dark_images": dark_images,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Cross-task OMS <-> Pose17 & dark-image QC auditor")
    parser.add_argument("--oms", default="exports/after/oms.xml")
    parser.add_argument("--pose", default="exports/after/pose.xml")
    parser.add_argument("--manifest", default="qc/pack_manifest.jsonl")
    parser.add_argument("--images-dir", default="data/images")
    parser.add_argument("--out", default="")
    args = parser.parse_args(argv)

    img_dir = Path(args.images_dir) if args.images_dir else None
    report = audit_cross_task(Path(args.oms), Path(args.pose), Path(args.manifest), img_dir)
    text = json.dumps(report, indent=2, ensure_ascii=False)
    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
