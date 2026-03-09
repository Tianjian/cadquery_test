"""
测试所有示例
"""

import subprocess
import sys
from pathlib import Path

def run_example(filename):
    """运行单个示例"""
    print(f"\n{'='*50}")
    print(f"运行: {filename}")
    print('='*50)
    
    try:
        result = subprocess.run(
            [sys.executable, filename],
            cwd='examples',
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print(result.stdout)
            return True
        else:
            print(f"❌ 错误: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 异常: {e}")
        return False

def main():
    """运行所有示例"""
    examples = [
        "01_basic_joint.py",
        "02_connectors.py",
        "03_scara_robot.py",
        "04_6dof_arm.py",
        "05_delta_robot.py",
        "06_mobile_base.py"
    ]
    
    results = []
    for example in examples:
        results.append((example, run_example(example)))
    
    print(f"\n{'='*50}")
    print("测试总结")
    print('='*50)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for example, result in results:
        status = "✓ 通过" if result else "✗ 失败"
        print(f"{status}: {example}")
    
    print(f"\n总计: {passed}/{total} 通过")
    
    # 列出生成的文件
    exports_dir = Path("exports")
    if exports_dir.exists():
        files = list(exports_dir.glob("*.stl"))
        print(f"\n生成的 STL 文件 ({len(files)} 个):")
        for f in files:
            size = f.stat().st_size / 1024  # KB
            print(f"  - {f.name} ({size:.2f} KB)")

if __name__ == "__main__":
    main()
