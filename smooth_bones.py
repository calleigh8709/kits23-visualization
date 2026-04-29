import SimpleITK as sitk
import numpy as np
from skimage import measure
import struct, os

print("로드 중...")
img = sitk.ReadImage("bones_combined.mhd")
arr = sitk.GetArrayFromImage(img)
spacing = img.GetSpacing()  # (x, y, zimport SimpleITK as sitk
import numpy as np
from skimage import measure
from scipy.ndimage import gaussian_filter
import struct

print("로드 중...")
img = sitk.ReadImage("bones_combined.mhd")
arr = sitk.GetArrayFromImage(img).astype(np.float32)
spacing = img.GetSpacing()

print("Gaussian smoothing 적용 중...")
arr_smooth = gaussian_filter(arr, sigma=2.5)

print("Marching Cubes 실행 중...")
verts, faces, normals, _ = measure.marching_cubes(
    arr_smooth, level=0.5,
    spacing=(spacing[2], spacing[1], spacing[0])
)

print("STL 저장 중...")
with open("bones_smooth.stl", "wb") as f:
    f.write(b'\0' * 80)
    f.write(struct.pack('<I', len(faces)))
    for face in faces:
        n = normals[face[0]]
        f.write(struct.pack('<fff', *n))
        for v in face:
            f.write(struct.pack('<fff', *verts[v]))
        f.write(struct.pack('<H', 0))

print(f"완료! bones_smooth.stl ({len(faces):,} faces)")
