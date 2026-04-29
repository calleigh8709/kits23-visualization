import nibabel as nib
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

ct = nib.load("dataset/case_00000/imaging.nii.gz")
seg = nib.load("dataset/case_00000/segmentation.nii.gz")

ct_vol = ct.get_fdata()
seg_vol = seg.get_fdata()

print(f"CT shape: {ct_vol.shape}")
print(f"HU range: {ct_vol.min():.0f} ~ {ct_vol.max():.0f}")

def window(vol, ww=400, wl=40):
    lo, hi = wl - ww/2, wl + ww/2
    return np.clip((vol - lo) / (hi - lo), 0, 1)

ct_w = window(ct_vol)

fig, ax = plt.subplots(1, 1, figsize=(8, 8))
plt.subplots_adjust(bottom=0.15)

z = ct_vol.shape[0] // 2

im = ax.imshow(ct_w[z], cmap="gray")
ax.set_title(f"Axial z={z}")

def update(val):
    z = int(slider.val)
    im.set_data(ct_w[z])
    overlay = np.zeros((*ct_w[z].shape, 4))
    overlay[seg_vol[z] == 1] = [1, 0, 0, 0.4]
    overlay[seg_vol[z] == 2] = [1, 1, 0, 0.5]
    if hasattr(update, 'ov'):
        update.ov.remove()
    update.ov = ax.imshow(overlay)
    ax.set_title(f"Axial z={z}")
    fig.canvas.draw_idle()

ax_slider = plt.axes([0.2, 0.04, 0.6, 0.03])
slider = Slider(ax_slider, "Z", 0, ct_vol.shape[0]-1, valinit=z, valstep=1)
slider.on_changed(update)
update(z)
plt.show()
