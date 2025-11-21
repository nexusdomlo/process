import open3d as o3d

pcd = o3d.io.read_point_cloud("C:\\Abandon\\PCD_Data\\1117pcd\\5m-30mlaihui.pcd")
pcd_down = pcd.voxel_down_sample(voxel_size=1)  # 调整 voxel_size 直到点数接近目标
print("下采样后点数:", len(pcd_down.points))
o3d.io.write_point_cloud("C:\\Abandon\\PCD_Data\\1117pcd\\down\\downsampled.pcd", pcd_down)