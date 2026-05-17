# BI Dashboard 启动指南

## 环境要求

| 组件 | 最低版本 | 验证命令 |
|------|----------|----------|
| Node.js | 24.x | `node --version` |
| npm | 11.x | `npm --version` |
| Python | 3.12+ | `python --version` |

---

## 第一步：启动后端 (FastAPI)

打开终端，进入项目根目录后执行：

```bash
cd backend

# 安装依赖（仅首次需要）
pip install -r requirements.txt

# 启动后端
python main.py
```

启动成功后会看到类似输出：

```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Started reloader process
INFO:     Started server process
```

验证后端是否正常：

```bash
curl http://localhost:8000/api/health
# 返回: {"status":"ok","timestamp":"..."}
```

---

## 第二步：启动前端 (Next.js)

**新开一个终端**，进入项目根目录后执行：

```bash
cd frontend

# 安装依赖（仅首次需要）
npm install

# 启动开发服务器
npm run dev
```

启动成功后会看到：

```
▲ Next.js 16.2.6 (Turbopack)
- Local:   http://localhost:3000
✓ Ready
```

---

## 第三步：打开浏览器

访问 **http://localhost:3000** 即可看到 BI Dashboard。

---

## 常见问题

### 前端显示 "Failed to connect to backend"

后端未启动，或者后端端口被占用。检查后端是否在 `:8000` 上运行。

### 后端端口被占用

修改 `backend/main.py` 最后一行的端口号，同时启动前端时设置环境变量：

```bash
# 后端改为 8001
uvicorn.run("main:app", host="0.0.0.0", port=8001, reload=True)

# 前端指向新端口
export NEXT_PUBLIC_API_URL="http://localhost:8001"
npm run dev
```

### 前端端口被占用 (3000)

Next.js 会自动尝试 3001、3002 等端口，无需手动处理。

### pip install 报权限错误

```bash
pip install --user -r requirements.txt
```

---

## 快速启动（一键脚本）

创建 `start.sh` 放在项目根目录：

```bash
#!/bin/bash
echo "Starting BI Dashboard..."

# 启动后端
cd backend
pip install -r requirements.txt > /dev/null 2>&1
python main.py &
BACKEND_PID=$!
cd ..

# 等待后端就绪
sleep 2

# 启动前端
cd frontend
npm install > /dev/null 2>&1
npm run dev &
FRONTEND_PID=$!
cd ..

echo "Backend:  http://localhost:8000"
echo "Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop both services"

trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null" EXIT
wait
```

```bash
chmod +x start.sh
./start.sh
```
