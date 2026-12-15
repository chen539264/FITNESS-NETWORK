# 健身饮食指南

Streamlit 自定义组件保留原站布局、样式与轮播脚本。无需 SQL Server 或 IIS。

## 云端部署

1. 解压后将 app.py、requirements.txt、food.json、ui 目录、.streamlit 目录及本说明放入 GitHub 仓库根目录。保留文件名大小写。
2. 登录 [Streamlit Community Cloud](https://share.streamlit.io/)，创建应用，选择仓库和分支，入口填写 app.py。
3. 高级设置选择 Python 3.12，确认访问范围后部署。打开生成的地址，检查轮播、查询与食谱。

[官方部署说明](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)

## 本地运行

在项目根目录使用 Python 3.12 依次运行

    python -m pip install -r requirements.txt
    python -m streamlit run app.py

## 数据与显示

- food.json 是原数据库的快照。35 条预设和两条初始食谱（燕麦牛奶碗、鸡胸肉沙拉）会发给每位访问者。若不想展示初始食谱，发布前移除 preset 为 false 的两条对象并保持 JSON 格式有效。
- 食谱修改保存在同一浏览器、同一站点的 localStorage，清除网站数据会重置。查询列表使用 sessionStorage。不同设备、浏览器及本地与云端地址之间不共享修改。共用浏览器配置的访客能看到彼此保存的内容。
- 原站使用 1180 像素固定宽度。窄屏可横向滚动。饮食计划、运动指南沿用原站的占位导航。系统缺少宋体、黑体或微软雅黑时，浏览器会替换字体。
