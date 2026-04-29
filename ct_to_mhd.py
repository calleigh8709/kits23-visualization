import SimpleITK as sitk

print("로드 중...")
img = sitk.ReadImage("dataset/case_00000/imaging.nii.gz")
print(f"Size: {img.GetSize()}")
print(f"Spacing: {img.GetSpacing()}")

print("MHD 저장 중...")
sitk.WriteImage(img, "kidney_ct.mhd")
print("완료! kidney_ct.mhd + kidney_ct.raw")
