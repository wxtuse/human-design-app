# 人类图H5测评小程序

一个基于Web的人类图（Human Design）测评工具，用户输入出生信息后自动生成人类图和基础解读。

## 功能特点

- 🌟 输入姓名、出生日期时间、出生地，生成个人人类图
- 📊 自动计算类型、权威、轮廓、定义
- 🎨 精美的深色主题UI，适合移动端
- 💾 用户数据保存到Supabase数据库
- 🔗 引导用户私信获取深度解读（变现钩子）

## 技术栈

- **前端**: 纯HTML/CSS/JavaScript (Vercel部署)
- **后端**: Python FastAPI + pyswisseph (Railway部署)
- **数据库**: Supabase PostgreSQL

## 部署步骤

### 1. 创建Supabase数据库

1. 访问 [supabase.com](https://supabase.com) 注册账号
2. 创建新项目
3. 进入 SQL Editor，执行 `database/schema.sql` 中的SQL语句
4. 在 Project Settings → API 中获取:
   - `Project URL` (SUPABASE_URL)
   - `anon public` API Key (SUPABASE_KEY)

### 2. 部署后端到Railway

1. 访问 [railway.app](https://railway.app) 用GitHub登录
2. 创建新项目 → Deploy from GitHub repo
3. 上传代码到GitHub仓库，选择该仓库
4. 添加环境变量:
   - `SUPABASE_URL` = 你的Supabase URL
   - `SUPABASE_KEY` = 你的Supabase anon key
   - `ADMIN_PASSWORD` = 管理后台密码（查看用户数据用）
5. 部署后会获得一个URL，如 `https://human-design-api.up.railway.app`

### 3. 部署前端到Vercel

1. 访问 [vercel.com](https://vercel.com) 用GitHub登录
2. 创建新项目 → Import Git Repository
3. 选择 `frontend` 文件夹作为根目录
4. 修改 `vercel.json` 中的后端URL:
   ```json
   {"source": "/api/(.*)", "destination": "https://your-backend-url.railway.app/api/$1"}
   ```
5. 部署后会获得一个URL，如 `https://human-design-app.vercel.app`

### 4. 配置完成

- 前端访问: `https://your-frontend.vercel.app`
- 后端API: `https://your-backend.railway.app`
- 查看数据: `https://your-backend.railway.app/api/records?password=你的密码`

## 本地开发

```bash
# 后端
cd backend
pip install -r requirements.txt
python main.py

# 前端
# 直接用浏览器打开 frontend/index.html
# 或使用Live Server等工具
```

## 项目结构

```
human-design-app/
├── backend/
│   ├── main.py              # FastAPI主程序
│   ├── calculator.py        # 人类图计算逻辑
│   ├── city_timezone.py     # 城市时区数据
│   ├── interpretations.py   # 解读文字库
│   ├── requirements.txt
│   ├── Procfile
│   └── .env.example
├── frontend/
│   ├── index.html           # 前端页面
│   └── vercel.json
├── database/
│   └── schema.sql           # 数据库表结构
└── README.md
```

## 变现建议

1. **免费测评引流**: 提供基础人类图生成，吸引用户
2. **私域沉淀**: 引导用户添加微信/私信获取深度解读
3. **付费服务**:
   - 深度个人解读 (¥199-599)
   - 关系合盘解读 (¥299-899)
   - 年度运势解读 (¥399-999)
   - 人类图课程 (¥999-2999)

## 注意事项

- 出生时间不确定的用户，系统默认使用12:00计算
- 城市数据库包含中国主要城市和部分国际城市
- 如需更多城市，可在 `city_timezone.py` 中添加
