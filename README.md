# 对点云数据进行一个处理

## 获取部分范围的点云，并将其染成红色来显示
由于火星无人机这里的这个激光雷达它是侧着放的，所以导致这个坐标轴进行了一个翻转，x轴不变，你把z轴和y轴对调就能理解了
```
python rangePCD.py src_path --min x y z --max x y z
```

## 旋转平移点云去制作数据
自己在源码处修改数据
```
python RTdata.py
```

## 将modelnet数据可视化
```
python visualize_modelnet_sample.py 
```
## 降采样
```
python voxel_down.py
```