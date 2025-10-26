# 🧩 KTX1 변환 자동화 스크립트 (ETC2_RGBA)

이 스크립트는 **폴더 내 모든 PNG / JPG 이미지를 KTX1 (ETC2_RGBA)** 형식으로 자동 변환하고,
변환된 결과로 **원본 이미지를 덮어씌우는** Python 도구입니다.
ETC2_RGBA 포맷은 투명도(Alpha)를 지원하므로, 투명 배경이 있는 이미지도 정상적으로 처리됩니다.

---

## 📦 준비물

1. **PVRTexToolCLI 설치**

    - [Imagination Technologies 공식 페이지](https://developer.imaginationtech.com/pvrtextool-downloads/)에서
      Windows용 **PVRTexTool**을 다운로드합니다.
    - 설치 후 `PVRTexToolCLI.exe`의 경로를 확인하세요.
      예:

        ```
        C:\Program Files\Imagination Technologies\PVRTexTool\CLI\PVRTexToolCLI.exe
        ```

2. **환경변수 등록 (선택사항)**
   PowerShell에서 전역으로 실행하고 싶다면, 아래 명령으로 환경 변수에 추가할 수 있습니다:

    ```powershell
    setx PATH "$env:PATH;C:\Program Files\Imagination Technologies\PVRTexTool\CLI"
    ```

    (등록 후 PowerShell을 재시작해야 적용됩니다.)

3. **Python 3.8 이상 설치**

    - [https://www.python.org/downloads/](https://www.python.org/downloads/) 에서 설치 가능합니다.
    - 설치 후 아래 명령어로 버전을 확인합니다.

        ```powershell
        python --version
        ```

---

## ⚙️ 스크립트 내용

```python
import os
import subprocess

# PVRTexToolCLI.exe 경로 (환경변수 등록 시 "PVRTexToolCLI.exe" 만 입력)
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
                "-f", "ETC2_RGBA",      # ETC2 + 알파 지원
                "-q", "pvrtchigh",      # 고품질 압축
                "-yflip"                # y축 반전
            ]

            print(f"Converting {input_path} -> {temp_output}")
            subprocess.run(cmd, check=True)

            # 변환 완료 후 원본 대체
            os.replace(temp_output, output_path)
            print(f"Replaced original file: {output_path}")

print("✅ 모든 이미지를 KTX1 ETC2_RGBA 형식으로 변환 완료했습니다.")
```

---

## 🚀 사용 방법

1. 위 코드를 `convert_to_ktx.py`로 저장합니다.

2. PowerShell을 열고 스크립트가 있는 경로로 이동합니다.

    ```powershell
    cd "C:\Users\YourName\Desktop"
    ```

3. 실행합니다.

    ```powershell
    python convert_to_ktx.py
    ```

4. 변환할 **최상위 폴더 경로**를 입력합니다. 예:

    ```
    변환할 이미지가 있는 최상위 폴더 경로를 입력하세요: C:\Users\YourName\Pictures\textures
    ```

5. 완료되면 각 PNG/JPG 파일이 같은 이름의 **KTX1 (ETC2_RGBA)** 파일로 덮어씌워집니다.

---

## 🧠 참고

-   `-f ETC2_RGBA` → **투명도(Alpha)** 포함
-   `-f ETC2_RGB` → 투명도 미포함 (더 작은 용량)
-   `-q pvrtchigh` → 고품질 압축 (느리지만 이미지 보존률 높음)

    -   더 빠른 변환을 원하면 `-q pvrtcfast`로 변경 가능

-   `-yflip` → Y축 방향 반전 (KTX 표준 방향 맞춤)

---

## 🧩 결과 확인

### 1.1 KTX-Software 설치

KTX 변환 도구(`toktx`)와 정보 확인 도구(`ktxinfo`)는 **KTX-Software** 패키지에 포함되어 있습니다.
공식 GitHub 저장소에서 다운로드하거나 패키지 매니저로 설치할 수 있습니다.

-   GitHub: [https://github.com/KhronosGroup/KTX-Software](https://github.com/KhronosGroup/KTX-Software)

#### ✅ macOS (Homebrew)

```bash
brew install ktx-tools
```

#### ✅ Ubuntu / WSL

```bash
sudo apt update
sudo apt install ktx-tools
```

#### ✅ Windows (Chocolatey)

```bash
choco install ktx-tools
```

> 만약 위 명령어가 작동하지 않는다면 GitHub Releases 페이지에서 `KTX-Software`의 최신 zip을 다운로드한 뒤,
> 압축을 풀고 `bin/` 폴더를 환경 변수 PATH에 추가하세요.

변환된 `.ktx` 파일 정보를 확인하려면 다음 명령을 사용하세요:

```powershell
ktxinfo your_image.ktx
```

정상적으로 변환되었다면 아래처럼 표시됩니다:

```
identifier: «KTX 11»
glInternalformat: GL_COMPRESSED_RGBA8_ETC2_EAC
glBaseInternalformat: GL_RGBA
KTXorientation: S=r,T=d
```

---

## ✅ 요약

| 항목         | 설명               |
| ------------ | ------------------ |
| 출력 포맷    | KTX1 (ETC2_RGBA)   |
| 알파(투명도) | 지원               |
| 압축 품질    | 고품질 (pvrtchigh) |
| 입력 지원    | JPG, PNG           |
| 결과         | 원본 파일 덮어쓰기 |

---

🟢 **결과적으로** 이 스크립트를 사용하면
모든 JPG/PNG 이미지를 앱에서 바로 쓸 수 있는 **KTX1 ETC2_RGBA 포맷**으로 자동 변환할 수 있습니다.
