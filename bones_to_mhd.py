import SimpleITK as sitk
import numpy as np
import os

# 뼈 관련 파일 목록
bone_files = [
    "clavicula_left", "clavicula_right",
    "femur_left", "femur_right",
    "humerus_left", "humerus_right",
    "hip_left", "hip_right",
    "sacrum", "sternum",
    "rib_left_1", "rib_left_2", "rib_left_3", "rib_left_4", "rib_left_5",
    "rib_left_6", "rib_left_7", "rib_left_8", "rib_left_9", "rib_left_10",
    "rib_left_11", "rib_left_12",
    "rib_right_1", "rib_right_2", "rib_right_3", "rib_right_4", "rib_right_5",
    "rib_right_6", "rib_right_7", "rib_right_8", "rib_right_9", "rib_right_10",
    "rib_right_11", "rib_right_12",
    "vertebrae_L1", "vertebrae_L2", "vertebrae_L3", "vertebrae_L4", "vertebrae_L5",
    "vertebrae_T1", "vertebrae_T2", "vertebrae_T3", "vertebrae_T4", "vertebrae_T5",
    "vertebrae_T6", "vertebrae_T7", "vertebrae_T8", "vertebrae_T9", "vertebrae_T10",
    "vertebrae_T11", "vertebrae_T12",
    "vertebrae_C1", "vertebrae_C2", "vertebrae_C3", "vertebrae_C4",
    "vertebrae_C5", "vertebrae_C6", "vertebrae_C7",
]

folder = "segmentations_total"
ref = None
combined = None

for name in bone_files:
    path = os.path.join(folder, name + ".nii.gz")
    if not os.path.exists(path):
        print(f"없음: {name}")
        continue
    img = sitk.ReadImage(path)
    arr = sitk.GetArrayFromImage(img)
    if combined is None:
        combined = arr.copy()
        ref = img
    else:
        combined = np.maximum(combined, arr)
    print(f"추가: {name}")

print("MHD 저장 중...")
out = sitk.GetImageFromArray(combined.astype(np.uint8))
out.CopyInformation(ref)
sitk.WriteImage(out, "bones_combined.mhd")
print("완료! bones_combined.mhd")
