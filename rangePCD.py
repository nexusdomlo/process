import argparse
import open3d as o3d
import numpy as np


parser = argparse.ArgumentParser(description="register_with_prior: src tgt (supports .pcd/.ply/.npy)")
parser.add_argument("src", help="source 点云 (.pcd/.ply/.npy)")
parser.add_argument("--min", nargs=3, type=float, required=True, help="范围最小值 x y z")
parser.add_argument("--max", nargs=3, type=float, required=True, help="范围最大值 x y z")
args = parser.parse_args()

pcd = o3d.io.read_point_cloud(args.src)
points = np.asarray(pcd.points)

aabb = pcd.get_axis_aligned_bounding_box()
min_bound = aabb.get_min_bound()
max_bound = aabb.get_max_bound()
print("点云范围最小值:", min_bound)
print("点云范围最大值:", max_bound)
# 默认颜色为灰色
# ...existing code...
colors = np.tile([1.0, 1.0, 1.0], (points.shape[0], 1))  # 默认白色

mask = np.all((points >= args.min) & (points <= args.max), axis=1)
print("红色点数量:", np.sum(mask))
colors[mask] = [1, 0, 0]  # 红色
pcd.colors = o3d.utility.Vector3dVector(colors)
pcd.estimate_normals()  # 新增：估算法线
o3d.visualization.draw_geometries([pcd])

# 新增：只保留红色点，生成新点云
# pcd_red = o3d.geometry.PointCloud()
# pcd_red.points = o3d.utility.Vector3dVector(points[mask])
# pcd_red.colors = o3d.utility.Vector3dVector(colors[mask])
# pcd_red.estimate_normals()
# o3d.io.write_point_cloud("red_points.pcd", pcd_red)
# print("已保存红色点云到 red_points.pcd")