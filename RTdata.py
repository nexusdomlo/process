import numpy as np
import open3d as o3d

def transform_point_cloud(points, R, t):
    """
    对点云进行旋转和平移
    :param points: (N, 3) 的点云数组
    :param R: (3, 3) 的旋转矩阵
    :param t: (3,) 的平移向量
    :return: 变换后的点云 (N, 3)
    """
    return np.dot(points, R.T) + t

if __name__ == "__main__":
    # 读取PCD文件
    pcd = o3d.io.read_point_cloud("data_2_cut.pcd")
    points = np.asarray(pcd.points)

    # 旋转矩阵（可修改）
    R = np.array([
        [1, 0, 0],
        [0, 0, -1],
        [0, 1, 0]
    ])

    # 平移向量（可修改）
    t = np.array([0, 0, 0])

    # 变换点云
    transformed_points = transform_point_cloud(points, R, t)

    # 保存变换后的点云
    pcd.points = o3d.utility.Vector3dVector(transformed_points)
    o3d.io.write_point_cloud("data_2_cut_transformed.pcd", pcd)
    print("变换后的点云已保存为 data_2_cut_transformed.pcd")