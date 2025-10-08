import json
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

screen_w = 2160
screen_h = 1350

json_file = "Mouse.json" #đường dẫn file json
image_file = "b1.png" #đường dẫn file ảnh


time_start = 0 # điểm bắt đầu thời gian
time_end = 43.693856716156006 # điểm kết thúc thời gian

with open(json_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

et_data = data['mouse_data']


if time_start is not None and time_end is not None:
    et_data = [d for d in et_data if time_start <= d['time'] <= time_end]

xs = [d['x'] for d in et_data]
ys = [d['y'] for d in et_data]

img = mpimg.imread(image_file)

fig = plt.figure(figsize=(3, 3))
plt.imshow(img, extent=[0, screen_w, screen_h, 0])


plt.plot(xs, ys, marker='o', color='blue', linewidth=0.8, markersize=1, zorder=2)


for i in range(len(xs)-1):
    plt.arrow(xs[i], ys[i], xs[i+1]-xs[i], ys[i+1]-ys[i],
              shape='full', lw=0, length_includes_head=True,
              head_width=10, head_length=10, color='orange', zorder=3, alpha=0.7)

plt.xlim([0, screen_w])
plt.ylim([0, screen_h])
plt.gca().set_aspect('equal', adjustable='box')
plt.gca().invert_yaxis()
plt.axis('off')
plt.tight_layout()
plt.show()
