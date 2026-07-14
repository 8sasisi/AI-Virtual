const { spawn } = require("child_process");
const path = require("path");

const ROOT = __dirname;
const BACKEND_DIR = path.join(ROOT, "backend");
const FRONTEND_DIR = path.join(ROOT, "frontend");
const VENV_PYTHON = path.join(BACKEND_DIR, "venv", "Scripts", "python.exe");

const backend = spawn(VENV_PYTHON, ["manage.py", "runserver"], {
  cwd: BACKEND_DIR,
  stdio: "inherit",
  shell: true,
});

const frontend = spawn("npx.cmd", ["next", "dev"], {
  cwd: FRONTEND_DIR,
  stdio: "inherit",
  shell: true,
});

console.log("Backend → http://localhost:8000");
console.log("Frontend → http://localhost:3000");

const cleanup = () => {
  backend.kill();
  frontend.kill();
  process.exit();
};

process.on("SIGINT", cleanup);
process.on("SIGTERM", cleanup);
