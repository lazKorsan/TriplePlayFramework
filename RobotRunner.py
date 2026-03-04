# RobotRunner.py
# C:\Users\user\PycharmProjects\meslina\RobotRunner.py

import os
import sys
import subprocess
import argparse
from datetime import datetime
from pathlib import Path


class RobotRunner:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.test_dir = self.project_root / "Tests"
        self.results_dir = self.project_root / "Results"

    def create_results_dir(self):
        """Results klasörünü oluştur"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.current_results_dir = self.results_dir / f"run_{timestamp}"
        self.current_results_dir.mkdir(parents=True, exist_ok=True)
        return self.current_results_dir

    def run_tests(self, tags=None, test_files=None, exclude=None, variable=None):
        """
        Robot testlerini çalıştır

        Args:
            tags: Çalıştırılacak tag'ler (örn: "smoke" veya "smokeANDcritical")
            test_files: Spesifik test dosyaları
            exclude: Hariç tutulacak tag'ler
            variable: Değişkenler (örn: "BROWSER:chrome")
        """

        # Results klasörünü hazırla
        results_dir = self.create_results_dir()

        # Robot komutunu oluştur
        cmd = ["robot"]

        # Output dizini ekle
        cmd.extend(["--outputdir", str(results_dir)])

        # Tag ekle
        if tags:
            if "," in tags:
                # Birden fazla tag (OR)
                cmd.extend(["--include", tags])
            else:
                cmd.extend(["--include", tags])

        # Hariç tut
        if exclude:
            cmd.extend(["--exclude", exclude])

        # Değişken ekle
        if variable:
            for var in variable.split(","):
                cmd.extend(["--variable", var.strip()])

        # Log seviyesi
        cmd.extend(["--loglevel", "INFO"])

        # Test dosyalarını belirle
        if test_files:
            # Spesifik dosyalar
            for test_file in test_files.split(","):
                test_path = self.test_dir / test_file.strip()
                cmd.append(str(test_path))
        else:
            # Tüm testleri çalıştır
            cmd.append(str(self.test_dir))

        # Komutu yazdır
        print(f"\n🚀 Çalıştırılan komut: {' '.join(cmd)}\n")

        # Testleri çalıştır
        try:
            result = subprocess.run(cmd, capture_output=True, text=True)

            # Çıktıyı yazdır
            print(result.stdout)
            if result.stderr:
                print("Hatalar:", result.stderr)

            # Sonuçları kaydet
            self.save_results(result)

            return result.returncode

        except Exception as e:
            print(f"❌ Hata: {e}")
            return 1

    def save_results(self, result):
        """Test sonuçlarını kaydet"""
        result_file = self.current_results_dir / "test_summary.txt"
        with open(result_file, "w", encoding="utf-8") as f:
            f.write(f"Test Çalıştırma Zamanı: {datetime.now()}\n")
            f.write("=" * 50 + "\n")
            f.write(result.stdout)
            if result.stderr:
                f.write("\nHATALAR:\n")
                f.write(result.stderr)

    def list_tests(self):
        """Mevcut test dosyalarını listele"""
        print("\n📁 Mevcut Test Dosyaları:")
        print("-" * 40)
        for robot_file in self.test_dir.glob("*.robot"):
            print(f"  • {robot_file.name}")
            # Tag'leri göster (basit parsing)
            with open(robot_file, "r", encoding="utf-8") as f:
                content = f.read()
                if "[Tags]" in content:
                    print(f"    Tags içeriyor")

    def open_report(self):
        """Son test raporunu aç"""
        import webbrowser
        report_file = self.current_results_dir / "report.html"
        if report_file.exists():
            webbrowser.open(str(report_file))
            print(f"📊 Rapor açıldı: {report_file}")
        else:
            print("❌ Rapor dosyası bulunamadı!")


def main():
    parser = argparse.ArgumentParser(description="Robot Test Runner")
    parser.add_argument("--tags", help="Çalıştırılacak tag'ler (örn: smoke,login)")
    parser.add_argument("--exclude", help="Hariç tutulacak tag'ler")
    parser.add_argument("--files", help="Test dosyaları (örn: basePageTest.robot,login.robot)")
    parser.add_argument("--variable", help="Değişkenler (örn: BROWSER:chrome,ENV:test)")
    parser.add_argument("--list", action="store_true", help="Testleri listele")
    parser.add_argument("--open-report", action="store_true", help="Son raporu aç")

    args = parser.parse_args()

    runner = RobotRunner()

    if args.list:
        runner.list_tests()
        return

    if args.open_report:
        runner.open_report()
        return

    # Testleri çalıştır
    print("=" * 60)
    print("🤖 ROBOT TEST RUNNER")
    print("=" * 60)

    return_code = runner.run_tests(
        tags=args.tags,
        test_files=args.files,
        exclude=args.exclude,
        variable=args.variable
    )

    print("\n" + "=" * 60)
    if return_code == 0:
        print("✅ TÜM TESTLER BAŞARILI!")
    else:
        print(f"❌ TESTLERDE HATA! (Kod: {return_code})")
    print("=" * 60)

    # Raporu otomatik aç
    runner.open_report()

    sys.exit(return_code)


if __name__ == "__main__":
    main()