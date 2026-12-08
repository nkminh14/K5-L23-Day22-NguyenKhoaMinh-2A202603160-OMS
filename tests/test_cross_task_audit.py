from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

from oms_lab.xmlio import write_images_xml
from src.cross_task_audit import audit_cross_task, main


def _make_manifest(path: Path) -> None:
    rows = [
        {"image_uid": "u1", "file_name": "img_dark.jpg", "width": 100, "height": 80, "split": "work", "pose_required": True},
        {"image_uid": "u2", "file_name": "img_bright.jpg", "width": 100, "height": 80, "split": "work", "pose_required": False},
    ]
    path.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")


def test_cross_task_detects_missing_pose_child_seat_and_dark_image(tmp_path: Path) -> None:
    manifest = tmp_path / "pack_manifest.jsonl"
    _make_manifest(manifest)

    img_dir = tmp_path / "images"
    img_dir.mkdir()
    Image.new("RGB", (100, 80), color=(8, 8, 10)).save(img_dir / "img_dark.jpg")
    Image.new("RGB", (100, 80), color=(140, 140, 140)).save(img_dir / "img_bright.jpg")

    oms_xml = tmp_path / "oms.xml"
    pose_xml = tmp_path / "pose.xml"
    write_images_xml(
        [
            {
                "name": "img_dark.jpg",
                "width": 100,
                "height": 80,
                "boxes": [
                    {
                        "label": "person",
                        "bbox": [10, 10, 60, 70],
                        "occluded": True,
                        "attributes": {"seat": "S3", "age": "child", "belt": "unknown", "can_review": "true"},
                    }
                ],
                "poses": [],
            },
            {"name": "img_bright.jpg", "width": 100, "height": 80, "boxes": [], "poses": []},
        ],
        oms_xml,
    )
    write_images_xml(
        [{"name": "img_dark.jpg", "width": 100, "height": 80, "boxes": [], "poses": []}],
        pose_xml,
    )

    result = audit_cross_task(oms_xml, pose_xml, manifest, img_dir)
    codes = {row["code"] for row in result["findings"]}
    assert "A_POSE_MISSING_NEEDS_SCOPE_NOTE" in codes
    assert "A_CHILD_WITHOUT_SEAT_BOX" in codes
    assert [row["file_name"] for row in result["dark_images"]] == ["img_dark.jpg"]

    out_json = tmp_path / "audit.json"
    assert main(["--oms", str(oms_xml), "--pose", str(pose_xml), "--manifest", str(manifest), "--images-dir", str(img_dir), "--out", str(out_json)]) == 0
    assert out_json.is_file()
