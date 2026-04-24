
from common.log_utils import print_info, print_success, print_error, print_debug
import os
import datetime
import json
import sys
import pytest
import subprocess
import webbrowser
import platform
import ctypes
from loguru import logger

# ==================== 第一步：配置彩色日志（全局生效） ====================
# Windows 系统强制启用 ANSI 颜色支持（兼容PyCharm）
if platform.system() == "Windows":
    # 方案1：修改注册表（永久生效）
    try:
        import winreg
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Console", 0, winreg.KEY_WRITE)
        winreg.SetValueEx(key, "VirtualTerminalLevel", 0, winreg.REG_DWORD, 1)
        winreg.CloseKey(key)
    except:
        pass
    # 方案2：修改控制台模式（临时生效）
    try:
        kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
        hConsole = kernel32.GetStdHandle(-11)  # STD_OUTPUT_HANDLE
        mode = ctypes.c_uint32()
        kernel32.GetConsoleMode(hConsole, ctypes.byref(mode))
        mode.value |= 0x0004  # ENABLE_VIRTUAL_TERMINAL_PROCESSING
        kernel32.SetConsoleMode(hConsole, mode)
    except Exception as e:
        print(f"[WARNING] 启用终端颜色失败: {e}")

# 移除默认日志处理器
logger.remove()

# 自定义日志格式 + 强制指定颜色（适配PyCharm）
LOG_FORMAT = (
    "<white>{time:YYYY-MM-DD HH:mm:ss}</white> | "
    "<level>{level: <8}</level> | "
    "<white>{message}</white>"
)

# 自定义日志级别颜色（覆盖默认，确保PyCharm识别）
logger.level("INFO", color="<cyan>")       # 青色
logger.level("SUCCESS", color="<green>")   # 绿色
logger.level("WARNING", color="<yellow>")  # 黄色
logger.level("ERROR", color="<red>")       # 红色
logger.level("DEBUG", color="<magenta>")   # 紫色

# 添加彩色控制台输出（强制开启colorize）
logger.add(
    sys.stdout,
    format=LOG_FORMAT,
    level="DEBUG",
    colorize=True,          # 强制开启颜色
    enqueue=True,
    backtrace=False,
    diagnose=False
)

# 可选：文件日志（无颜色）
log_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")
os.makedirs(log_dir, exist_ok=True)
logger.add(
    os.path.join(log_dir, "app_{time:YYYY-MM-DD}.log"),
    format="{time:YYYY-MM-DD HH:mm:ss} | {level:<8} | {message}",
    level="DEBUG",
    rotation="1 day",
    retention="7 days"
)

# ==================== 以下原有函数（print_info/print_error等）保持不变 ====================
# def print_info(msg):
#     """彩色打印INFO信息（青色）"""
#     print_info(msg)
#
# def print_error(msg):
#     """彩色打印ERROR信息（红色）"""
#     print_error(msg)
#
# def print_success(msg):
#     """彩色打印SUCCESS信息（绿色）"""
#     print_success(msg)
#
# def print_warning(msg):
#     """彩色打印WARNING信息（黄色）"""
#     logger.warning(msg)

# 其余代码（setup_directories/run_tests等）完全不变...

# ==================== 原有配置逻辑（无修改） ====================
def setup_directories():
    """创建报告目录结构"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    base_report_dir = os.path.join(current_dir, 'reports')

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    html_report_dir = os.path.join(base_report_dir, 'html', timestamp)
    json_report_dir = os.path.join(base_report_dir, 'json', timestamp)
    simple_report_dir = os.path.join(base_report_dir, 'simple_html', timestamp)

    for dir_path in [json_report_dir, html_report_dir, simple_report_dir]:
        os.makedirs(dir_path, exist_ok=True)

    print_info(f"JSON 报告路径: {json_report_dir}")
    print_info(f"HTML 报告路径: {html_report_dir}")
    print_info(f"简单报告路径: {simple_report_dir}")

    return current_dir, html_report_dir, json_report_dir, simple_report_dir, timestamp

# ==================== 核心功能（仅替换部分打印为彩色） ====================
def run_tests(json_report_dir):
    """执行测试 - 无论成功失败都继续"""
    print_info("开始执行测试...")

    try:
        exit_code = pytest.main([
            'testcases/',
            '--alluredir', json_report_dir,
            '-v',
            '-s',
            '--tb=short'
        ])

        if exit_code == 0:
            print_success("✅ 所有测试通过！")  # 绿色
        elif exit_code == 1:
            print_warning("⚠️ 部分测试失败 - 测试报告会显示失败详情")  # 黄色
        elif exit_code == 5:
            print_warning("⚠️ 未发现测试用例")  # 黄色
        else:
            print_info(f"测试执行结果码: {exit_code}")

        return exit_code, True

    except Exception as e:
        print_error(f"测试执行异常: {str(e)}")  # 红色
        return 1, False

def generate_allure_report(json_report_dir, html_report_dir):
    """生成 Allure HTML 报告"""
    print_info("开始生成 Allure HTML 报告...")

    allure_cmd_path = r"C:\Users\Lenovo\scoop\shims\allure.cmd"

    if not os.path.exists(allure_cmd_path):
        print_error(f"Allure 命令未找到: {allure_cmd_path}")  # 红色
        return False, None

    try:
        result = subprocess.run([
            allure_cmd_path,
            "generate",
            json_report_dir,
            "-o",
            html_report_dir,
            "--clean"
        ], capture_output=True, text=True, timeout=60)

        if result.returncode != 0:
            print_error(f"Allure 报告生成失败: {result.stderr}")  # 红色
            return False, allure_cmd_path

        print_success("✅ Allure 报告生成成功！")  # 绿色
        return True, allure_cmd_path

    except subprocess.TimeoutExpired:
        print_error("❌ Allure 报告生成超时")  # 红色
        return False, allure_cmd_path
    except Exception as e:
        print_error(f"❌ 报告生成异常: {str(e)}")  # 红色
        return False, allure_cmd_path

def generate_beautiful_html_report(json_report_dir, simple_report_dir, timestamp):
    """生成带颜色、分组、错误信息的美观 HTML 报告"""
    print_info("📦 生成美观 HTML 报告...")

    output_file = os.path.join(simple_report_dir, f"测试报告_{timestamp}.html")

    # 收集测试结果
    test_cases = []
    json_files = []

    if os.path.exists(json_report_dir):
        json_files = [f for f in os.listdir(json_report_dir) if f.endswith('-result.json')]

    for file in json_files:
        try:
            file_path = os.path.join(json_report_dir, file)
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                test_cases.append(data)
        except Exception as e:
            print_error(f"读取文件 {file} 失败: {e}")  # 红色

    if not test_cases:
        print_error("❌ 未找到测试数据")  # 红色
        return None

    # 按模块分组
    grouped = {}
    for test in test_cases:
        name = test.get('name', '未知用例')
        module = name.split('_')[0] if '_' in name else '其他'
        if module not in grouped:
            grouped[module] = []
        grouped[module].append(test)

    # 生成统计
    total = len(test_cases)
    passed = sum(1 for t in test_cases if t.get('status') == 'passed')
    failed = sum(1 for t in test_cases if t.get('status') == 'failed')
    broken = sum(1 for t in test_cases if t.get('status') == 'broken')
    skipped = sum(1 for t in test_cases if t.get('status') == 'skipped')

    # 生成 HTML
    html_content = generate_html_content(grouped, total, passed, failed, broken, skipped, timestamp)

    # 保存文件
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)

    print_success(f"✅ 美观 HTML 报告已生成: {output_file}")  # 绿色
    print_info(f"📁 文件大小: {os.path.getsize(output_file) / 1024:.1f} KB")

    return output_file

def generate_html_content(grouped, total, passed, failed, broken, skipped, timestamp):
    """生成 HTML 内容（原有逻辑无修改）"""
    # 生成模块分组内容
    module_sections = ""

    for module, tests in grouped.items():
        test_rows = ""
        passed_count = sum(1 for t in tests if t.get('status') == 'passed')
        failed_count = sum(1 for t in tests if t.get('status') == 'failed')
        broken_count = sum(1 for t in tests if t.get('status') == 'broken')
        skipped_count = sum(1 for t in tests if t.get('status') == 'skipped')

        for i, test in enumerate(tests, 1):
            status = test.get('status', 'unknown')
            name = test.get('name', f'测试用例 {i}')

            # 获取更详细的测试信息
            full_name = test.get('fullName', '')
            if full_name:
                # 从全名中提取更清晰的测试名
                name_parts = full_name.split('.')
                if len(name_parts) > 1:
                    name = name_parts[-1]

            duration = test.get('time', {}).get('duration', 0)
            duration_text = f"{duration / 1000:.2f}秒" if duration else "N/A"
            error_msg = test.get('statusDetails', {}).get('message', '')
            error_trace = test.get('statusDetails', {}).get('trace', '')

            error_html = ""
            if error_msg:
                error_html = f"""
                <div class="error-details">
                    <div class="error-title">❌ 错误信息</div>
                    <div class="error-message">{error_msg[:200]}{'...' if len(error_msg) > 200 else ''}</div>
                    {f'<div class="error-trace">{error_trace[:500]}{"..." if len(error_trace) > 500 else ""}</div>' if error_trace else ''}
                </div>"""

            # 根据状态获取图标
            status_icon = {
                'passed': '✅',
                'failed': '❌',
                'broken': '⚠️',
                'skipped': '⏸️',
                'unknown': '❓'
            }.get(status, '❓')

            test_rows += f"""
            <div class="test-row {status}">
                <div class="test-header">
                    <span class="test-status">{status_icon}</span>
                    <span class="test-number">{i}.</span>
                    <span class="test-name">{name}</span>
                    <span class="test-duration">{duration_text}</span>
                </div>
                {error_html}
            </div>"""

        module_sections += f"""
        <div class="module-group">
            <div class="module-title">
                <span class="module-icon">📁</span>
                <span class="module-name">{module}</span>
                <span class="module-stats">
                    <span class="stat passed">{passed_count}✅</span>
                    <span class="stat failed">{failed_count}❌</span>
                    <span class="stat broken">{broken_count}⚠️</span>
                    <span class="stat skipped">{skipped_count}⏸️</span>
                </span>
            </div>
            <div class="module-content">
                {test_rows}
            </div>
        </div>"""

    # 计算百分比
    passed_percent = (passed / total * 100) if total > 0 else 0
    failed_percent = (failed / total * 100) if total > 0 else 0
    broken_percent = (broken / total * 100) if total > 0 else 0
    skipped_percent = (skipped / total * 100) if total > 0 else 0

    # 完整的 HTML
    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>自动化测试报告 - {timestamp}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft YaHei", sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            min-height: 100vh;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            overflow: hidden;
        }}

        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px 30px;
            text-align: center;
        }}

        .header h1 {{
            font-size: 36px;
            margin-bottom: 10px;
            font-weight: 700;
        }}

        .header .subtitle {{
            font-size: 18px;
            opacity: 0.9;
            margin-bottom: 5px;
        }}

        .header .time {{
            font-size: 16px;
            opacity: 0.8;
        }}

        .summary {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            padding: 30px;
            background: #f8f9fa;
        }}

        .summary-card {{
            background: white;
            padding: 25px;
            border-radius: 10px;
            text-align: center;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            transition: all 0.3s ease;
            cursor: pointer;
        }}

        .summary-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 8px 15px rgba(0,0,0,0.2);
        }}

        .summary-card.total {{
            border-top: 5px solid #667eea;
        }}

        .summary-card.passed {{
            border-top: 5px solid #10b981;
        }}

        .summary-card.failed {{
            border-top: 5px solid #ef4444;
        }}

        .summary-card.broken {{
            border-top: 5px solid #f59e0b;
        }}

        .summary-card.skipped {{
            border-top: 5px solid #6b7280;
        }}

        .summary-card .number {{
            font-size: 40px;
            font-weight: 800;
            margin: 10px 0;
        }}

        .summary-card .label {{
            font-size: 16px;
            color: #6b7280;
        }}

        .summary-card.total .number {{
            color: #667eea;
        }}

        .summary-card.passed .number {{
            color: #10b981;
        }}

        .summary-card.failed .number {{
            color: #ef4444;
        }}

        .summary-card.broken .number {{
            color: #f59e0b;
        }}

        .summary-card.skipped .number {{
            color: #6b7280;
        }}

        .summary-card .percent {{
            font-size: 18px;
            font-weight: 600;
            color: #6b7280;
            margin-top: 5px;
        }}

        .tests-section {{
            padding: 30px;
        }}

        .tests-section h2 {{
            font-size: 24px;
            font-weight: 600;
            margin-bottom: 25px;
            color: #374151;
            padding-bottom: 10px;
            border-bottom: 2px solid #e5e7eb;
        }}

        .module-group {{
            margin-bottom: 25px;
            background: white;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}

        .module-title {{
            background: linear-gradient(to right, #667eea, #764ba2);
            color: white;
            padding: 20px;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: space-between;
            transition: all 0.3s ease;
        }}

        .module-title:hover {{
            background: linear-gradient(to right, #764ba2, #667eea);
        }}

        .module-icon {{
            font-size: 20px;
            margin-right: 10px;
        }}

        .module-name {{
            font-size: 20px;
            font-weight: 600;
            flex: 1;
        }}

        .module-stats {{
            display: flex;
            gap: 15px;
        }}

        .stat {{
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 14px;
            font-weight: 600;
        }}

        .stat.passed {{
            background: rgba(16, 185, 129, 0.2);
            color: #047857;
        }}

        .stat.failed {{
            background: rgba(239, 68, 68, 0.2);
            color: #b91c1c;
        }}

        .stat.broken {{
            background: rgba(245, 158, 11, 0.2);
            color: #92400e;
        }}

        .stat.skipped {{
            background: rgba(107, 114, 128, 0.2);
            color: #374151;
        }}

        .module-content {{
            padding: 20px;
            display: none;
        }}

        .module-content.active {{
            display: block;
        }}

        .test-row {{
            border-left: 4px solid #ddd;
            margin-bottom: 15px;
            padding: 20px;
            background: #f9fafb;
            border-radius: 8px;
            transition: all 0.3s ease;
        }}

        .test-row:hover {{
            transform: translateX(5px);
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }}

        .test-row.passed {{
            border-left-color: #10b981;
            background: linear-gradient(to right, rgba(16, 185, 129, 0.1), #f9fafb);
        }}

        .test-row.failed {{
            border-left-color: #ef4444;
            background: linear-gradient(to right, rgba(239, 68, 68, 0.1), #f9fafb);
        }}

        .test-row.broken {{
            border-left-color: #f59e0b;
            background: linear-gradient(to right, rgba(245, 158, 11, 0.1), #f9fafb);
        }}

        .test-row.skipped {{
            border-left-color: #6b7280;
            background: linear-gradient(to right, rgba(107, 114, 128, 0.1), #f9fafb);
        }}

        .test-header {{
            display: flex;
            align-items: center;
            gap: 15px;
            margin-bottom: 10px;
        }}

        .test-status {{
            font-size: 18px;
        }}

        .test-number {{
            font-weight: 600;
            color: #6b7280;
            min-width: 30px;
        }}

        .test-name {{
            flex: 1;
            font-weight: 500;
            color: #374151;
            font-size: 16px;
        }}

        .test-duration {{
            color: #6b7280;
            font-size: 14px;
            background: rgba(107, 114, 128, 0.1);
            padding: 4px 10px;
            border-radius: 12px;
        }}

        .error-details {{
            background: #fee2e2;
            border: 1px solid #fca5a5;
            border-radius: 8px;
            padding: 15px;
            margin-top: 10px;
            color: #7f1d1d;
            font-size: 14px;
            line-height: 1.5;
        }}

        .error-title {{
            font-weight: 600;
            margin-bottom: 8px;
            color: #dc2626;
        }}

        .error-message {{
            font-family: 'Consolas', 'Monaco', monospace;
            margin-bottom: 8px;
            white-space: pre-wrap;
            word-break: break-all;
        }}

        .error-trace {{
            font-family: 'Consolas', 'Monaco', monospace;
            font-size: 12px;
            color: #991b1b;
            padding: 8px;
            background: rgba(255, 255, 255, 0.5);
            border-radius: 4px;
            margin-top: 5px;
            white-space: pre-wrap;
            word-break: break-all;
        }}

        .footer {{
            text-align: center;
            padding: 20px;
            color: #6b7280;
            border-top: 1px solid #e5e7eb;
            background: #f9fafb;
        }}

        .expand-icon {{
            font-size: 12px;
            transition: transform 0.3s ease;
        }}

        .module-title.expanded .expand-icon {{
            transform: rotate(180deg);
        }}

        @media (max-width: 768px) {{
            .summary {{
                grid-template-columns: repeat(2, 1fr);
            }}

            .header h1 {{
                font-size: 28px;
            }}

            .module-title {{
                flex-direction: column;
                align-items: flex-start;
                gap: 10px;
            }}

            .module-stats {{
                align-self: flex-start;
            }}

            .test-header {{
                flex-wrap: wrap;
            }}

            .summary-card .number {{
                font-size: 32px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📊 自动化测试报告</h1>
            <div class="subtitle">测试执行统计报告</div>
            <div class="time">生成时间: {timestamp}</div>
        </div>

        <div class="summary">
            <div class="summary-card total">
                <div class="label">总用例数</div>
                <div class="number">{total}</div>
                <div class="percent">100%</div>
            </div>
            <div class="summary-card passed">
                <div class="label">通过</div>
                <div class="number">{passed}</div>
                <div class="percent">{passed_percent:.1f}%</div>
            </div>
            <div class="summary-card failed">
                <div class="label">失败</div>
                <div class="number">{failed}</div>
                <div class="percent">{failed_percent:.1f}%</div>
            </div>
            <div class="summary-card broken">
                <div class="label">损坏</div>
                <div class="number">{broken}</div>
                <div class="percent">{broken_percent:.1f}%</div>
            </div>
            <div class="summary-card skipped">
                <div class="label">跳过</div>
                <div class="number">{skipped}</div>
                <div class="percent">{skipped_percent:.1f}%</div>
            </div>
        </div>

        <div class="tests-section">
            <h2>测试用例详情</h2>
            {module_sections}
        </div>

        <div class="footer">
            <p>双击即可查看，无需任何依赖 | 生成时间: {timestamp}</p>
        </div>
    </div>

    <script>
        document.addEventListener('DOMContentLoaded', function() {{
            // 点击模块标题展开/折叠
            const moduleTitles = document.querySelectorAll('.module-title');
            moduleTitles.forEach(title => {{
                const content = title.nextElementSibling;

                // 创建展开图标
                const icon = document.createElement('span');
                icon.className = 'expand-icon';
                icon.textContent = '▼';
                title.appendChild(icon);

                // 默认展开第一个模块
                if (title.parentElement.firstElementChild === title.parentElement.querySelector('.module-title')) {{
                    content.classList.add('active');
                    title.classList.add('expanded');
                }}

                title.addEventListener('click', function() {{
                    content.classList.toggle('active');
                    this.classList.toggle('expanded');
                }});
            }});

            // 点击测试行显示/隐藏错误详情
            const testRows = document.querySelectorAll('.test-row');
            testRows.forEach(row => {{
                const errorDetails = row.querySelector('.error-details');
                if (errorDetails) {{
                    errorDetails.style.display = 'none';
                    const testHeader = row.querySelector('.test-header');
                    testHeader.style.cursor = 'pointer';
                    testHeader.addEventListener('click', function(e) {{
                        e.stopPropagation();
                        errorDetails.style.display = 
                            errorDetails.style.display === 'none' ? 'block' : 'none';
                    }});
                }}
            }});

            // 点击统计卡片筛选对应的测试
            const summaryCards = document.querySelectorAll('.summary-card');
            summaryCards.forEach(card => {{
                card.addEventListener('click', function() {{
                    const statusClass = this.className.split(' ')[1]; // passed, failed, etc.
                    if (statusClass) {{
                        const testRows = document.querySelectorAll('.test-row');
                        testRows.forEach(row => {{
                            row.style.display = statusClass === 'total' || row.classList.contains(statusClass) 
                                ? 'block' 
                                : 'none';
                        }});

                        // 显示所有模块标题
                        document.querySelectorAll('.module-title').forEach(title => {{
                            title.style.display = 'flex';
                        }});
                    }}
                }});
            }});
        }});
    </script>
</body>
</html>'''

    return html

def open_report(html_report_path):
    """打开报告文件"""
    if not os.path.exists(html_report_path):
        print_error(f"报告文件不存在: {html_report_path}")  # 红色
        return False

    try:
        webbrowser.open(f"file:///{html_report_path}")
        print_success(f"✅ 已打开 HTML 报告: {html_report_path}")  # 绿色
        return True
    except Exception as e:
        print_error(f"打开报告失败: {e}")  # 红色
        return False

# ==================== 主程序（仅替换部分打印为彩色） ====================
def main():
    """主程序"""
    print("=" * 50)
    print("测试报告生成器")
    print("=" * 50)

    # 1. 创建目录
    current_dir, html_report_dir, json_report_dir, simple_report_dir, timestamp = setup_directories()

    # 2. 执行测试
    test_exit_code, test_success = run_tests(json_report_dir)

    # 3. 检查是否有 JSON 报告文件
    json_files = []
    if os.path.exists(json_report_dir):
        json_files = [f for f in os.listdir(json_report_dir) if f.endswith('.json')]

    if not json_files:
        print_error("❌ 没有生成 JSON 报告文件，无法生成 HTML 报告")  # 红色
        sys.exit(1)

    print_info(f"📁 生成的 JSON 文件数: {len(json_files)}")

    # 4. 生成 Allure HTML 报告
    report_success, allure_cmd_path = generate_allure_report(json_report_dir, html_report_dir)

    if not report_success:
        print_error("❌ Allure HTML 报告生成失败")  # 红色
        # 继续生成简单报告

    # 5. 生成美观 HTML 报告
    beautiful_report = generate_beautiful_html_report(json_report_dir, simple_report_dir, timestamp)

    # 6. 打开报告
    if beautiful_report:
        open_report(beautiful_report)
    elif report_success and allure_cmd_path:
        print_info(f"📁 Allure 报告目录: {html_report_dir}")
        print_info("💡 如需查看 Allure 报告，请运行: allure open " + html_report_dir)

    # 7. 显示最终结果
    print("\n" + "=" * 50)
    if test_exit_code == 0:
        print_success("🎉 测试执行完成 - 全部通过！")  # 绿色
    elif test_exit_code == 1:
        logger.warning("⚠️ 测试执行完成 - 有失败的用例")  # 黄色
        print_info("💡 请查看报告中的失败详情")
    else:
        print_info(f"测试执行完成 - 状态码: {test_exit_code}")

    if beautiful_report:
        print_info(f"📄 美观 HTML 报告: {beautiful_report}")
        print_info("💡 双击此文件即可查看，无需任何依赖")

    if report_success:
        print_info(f"📁 Allure 报告目录: {html_report_dir}")

    print("=" * 50)
    return test_exit_code

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)