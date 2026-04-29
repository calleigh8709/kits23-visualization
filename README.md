# KiTS23 Kidney CT 3D Visualization Pipeline

3D visualization of kidney CT data from the KiTS23 dataset using TotalSegmentator for automated segmentation and ParaView for rendering.

## Results

![Bone and Kidney Visualization](images/bone_kidney.png)

## Pipeline

1. **Download** KiTS23 CT data
2. **Segment** organs automatically using TotalSegmentator (104 structures)
3. **Convert** segmentations to STL via Marching Cubes + Gaussian smoothing
4. **Visualize** in ParaView (bone + kidney overlay)

## Scripts

| Script | Description |
|--------|-------------|
| `download_kits.py` | Download KiTS23 case data |
| `visualize.py` | Interactive 2D slice viewer |
| `ct_to_mhd.py` | Convert CT to MHD for ParaView |
| `bones_to_mhd.py` | Merge bone segmentations |
| `smooth_bones.py` | Generate smooth bone STL (Marching Cubes) |
| `kidney_to_stl.py` | Generate kidney STL |

## Requirements

```bash
pip install nibabel numpy matplotlib scikit-image scipy SimpleITK TotalSegmentator
```

## Data

[KiTS23 Dataset](https://github.com/neheller/kits23) - Kidney Tumor Segmentation Challenge 2023
