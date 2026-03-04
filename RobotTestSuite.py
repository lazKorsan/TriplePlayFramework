# RobotTestSuite.py
import os
import sys
import subprocess
from datetime import datetime
from pathlib import Path
import json

from RobotRunner import RobotRunner


class RobotTestSuite:
    def __init__(self, name="Test Suite"):
        self.name = name
        self.project_root = Path(__file__).parent
        self.test_dir = self.project_root / "Tests"
        self.results_dir = self.project_root / "Results"
        self.test_results = []

    def run_test_group(self, group_name, tags=None, files=None):
        """Test grubu çalıştır"""
        print(f"\n📋 Test Grubu: {group_name}")
        print("-" * 40)

        runner = RobotRunner()
        result = runner.run_tests(tags=tags, test_files=files)

        self.test_results.append({
            "group": group_name,
            "tags": tags,
            "files": files,
            "result": result,
            "time": datetime.now()
        })

        return result

    def run_all_test_groups(self):
        """Tüm test gruplarını çalıştır"""
        print("\n🚀 TEST SUITE BAŞLATILIYOR")
        print("=" * 60)

        # Smoke testleri
        self.run_test_group("Smoke Tests", tags="smoke")

        # Login testleri
        self.run_test_group("Login Tests", tags="login")

        # Regression testleri
        self.run_test_group("Regression Tests", tags="regression")

        # Rapor oluştur
        self.generate_suite_report()

    def generate_suite_report(self):
        """Suite raporu oluştur"""
        report_file = self.results_dir / f"suite_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"

        html = f"""
        <html>
        <head>
            <title>Test Suite Raporu</title>
            <style>
                body {{ font-family: Arial; margin: 20px; }}
                .pass {{ color: green; }}
                .fail {{ color: red; }}
                table {{ border-collapse: collapse; width: 100%; }}
                th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                th {{ background-color: #4CAF50; color: white; }}
            </style>
        </head>
        <body>
            <h1>Test Suite Raporu: {self.name}</h1>
            <p>Rapor Tarihi: {datetime.now()}</p>

            <table>
                <tr>
                    <th>Test Grubu</th>
                    <th>Tags</th>
                    <th>Sonuç</th>
                    <th>Zaman</th>
                </tr>
        """

        for result in self.test_results:
            status = "✅ PASS" if result["result"] == 0 else "❌ FAIL"
            color = "pass" if result["result"] == 0 else "fail"
            html += f"""
                <tr>
                    <td>{result['group']}</td>
                    <td>{result['tags']}</td>
                    <td class="{color}">{status}</td>
                    <td>{result['time']}</td>
                </tr>
            """

        html += """
            </table>
        </body>
        </html>
        """

        with open(report_file, "w", encoding="utf-8") as f:
            f.write(html)

        print(f"\n📊 Suite raporu oluşturuldu: {report_file}")
        return report_file


# Kullanım
if __name__ == "__main__":
    suite = RobotTestSuite("MESLINA Test Suite")
    suite.run_all_test_groups()