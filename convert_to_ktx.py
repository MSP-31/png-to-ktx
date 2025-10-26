import os
import subprocess

# PVRTexToolCLI.exe 경로 (환경변수에 등록되어 있지 않다면 절대 경로)
PVRTEX_CMD = "PVRTexToolCLI.exe"

# 사용자에게 최상위 폴더 입력받기
ROOT_DIR = input("변환할 이미지가 있는 최상위 폴더 경로를 입력하세요: ").strip()

if not os.path.isdir(ROOT_DIR):
    print("유효하지 않은 폴더 경로입니다.")
    exit(1)

# 이미지 확장자 필터
EXTENSIONS = (".png", ".jpg", ".jpeg")

for subdir, _, files in os.walk(ROOT_DIR):
    for file in files:
        if file.lower().endswith(EXTENSIONS):
            input_path = os.path.join(subdir, file)
            output_path = input_path  # 원본 대체

            # 임시 KTX 출력 경로
            temp_output = input_path + ".ktx"

            cmd = [
                PVRTEX_CMD,
                "-i", input_path,       # 입력 이미지
                "-o", temp_output,      # 출력 KTX 파일
                "-f", "ETC2_RGBA",      # 알파 포함 ETC2 포맷
                "-q", "pvrtchigh",      # 퀄리티 옵션
                "-yflip"                # y축 뒤집기
            ]

            print(f"Converting {input_path} -> {temp_output}")
            subprocess.run(cmd, check=True)

            # 변환 완료 후 원본 대체
            os.replace(temp_output, output_path)
            print(f"Replaced original file: {output_path}")

print("모든 이미지를 KTX1 ETC2 형식으로 변환 완료했습니다.")
