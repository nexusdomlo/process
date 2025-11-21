import open3d as o3d
import os
import argparse
import sys

def main():
    """
    Loads and visualizes a single sample from the ModelNet40 dataset.
    """
    parser = argparse.ArgumentParser(description="Visualize a ModelNet40 sample")
    parser.add_argument('--dataset_path', type=str, required=True,
                        help="Path to the root of the ModelNet40 dataset directory.")
    args = parser.parse_args()

    # --- You can change this to view other models ---
    category = 'airplane'
    split = 'train'
    model_name = 'airplane_0001.off'
    # ------------------------------------------------

    # Construct the full path to the model file
    file_path = os.path.join(args.dataset_path, category, split, model_name)

    # Check if the file exists
    if not os.path.isfile(file_path):
        print(f"Error: Model file not found at '{file_path}'")
        print("Please ensure your --dataset_path is correct and the dataset is properly extracted.")
        sys.exit(1)

    print(f"Loading model: {file_path}")

    # 1. Load the 3D mesh from the .off file
    try:
        mesh = o3d.io.read_triangle_mesh(file_path)
    except Exception as e:
        print(f"Failed to read the mesh file: {e}")
        sys.exit(1)

    # Give the mesh some color and compute normals for better lighting
    mesh.paint_uniform_color([0.8, 0.8, 0.8])
    mesh.compute_vertex_normals()

    # Visualize the original mesh
    print("Showing the original 3D mesh. Close the window to continue.")
    o3d.visualization.draw_geometries([mesh], window_name="Original 3D Mesh")

    # 2. Sample a point cloud from the mesh
    # The number of points can be adjusted. 2048 is a common choice for visualization.
    number_of_points = 2048
    pcd = mesh.sample_points_uniformly(number_of_points=number_of_points)

    # Give the point cloud a color
    pcd.paint_uniform_color([0.0, 0.7, 0.2]) # Green

    # Visualize the sampled point cloud
    print(f"Showing a point cloud with {number_of_points} points sampled from the mesh.")
    o3d.visualization.draw_geometries([pcd], window_name="Sampled Point Cloud")

    print("Visualization complete.")

if __name__ == '__main__':
    main()
