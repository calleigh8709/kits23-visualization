import SimpleITK as sitk
import numpy as np
from skimage import measure
from scipy.ndimage import gaussian_filter
import struct

print("신장 세그멘테이션 로드 중...")
# KiTS 세그멘테이션에서 신장만 추출 (라벨 1)
seg = sitk.ReadImage("dataset/case_00000/segmentation.nii.gz")
arr = sitk.GetArrayFromImage(seg).astype(np.float32)
spacing = seg.GetSpacing()

kidney = (arr == 1).astype(np.float32)  # 1=신장
kidney_smooth = gaussian_filter(kidney, sigma=2.0)

print("Marching Cubes 실행 중...")
verts, faces, normals, _ = measure.marching_cubes(
    kidney_smooth, level=0.5,
    spacing=(spacing[2], spacing[1], spacing[0])
)

print("STL 저장 중...")
with open("kidney_smooth.stl", "wb") as f:
    f.write(b'\0' * 80)
    f.write(struct.pack('<I', len(faces)))
    for face in faces:
        n = normals[face[0]]
        f.write(struct.pack('<fff', *n))
        for v in face:
            f.write(struct.pack('<fff', *verts[v]))
        f.write(struct.pack('<H', 0))

print(f"완료! kidney_smooth.stl ({len(faces):,} faces)")
