1. 전체 학습 내용 요약
단계	학습 주제	핵심 내용
01	Anaconda 개념	가상환경과 라이브러리 이해
02	Anaconda 설치	설치 및 버전 확인
03	가상환경 관리	생성, 활성화, 비활성화, 삭제
04	라이브러리 설치	pip를 이용한 패키지 설치
05	고급 설치	버전 지정, 다중 설치, 업데이트
06	환경 내보내기 및 공유	YAML 파일을 통한 환경 복원
07	의존성 추출	pip freeze, pipreqs 활용

05번과 07번은 사이트에서 잠금 처리된 학습 항목이며, 설명을 위해 순서대로 번호를 부여했습니다.
2. Anaconda 기본 개념
Anaconda란?
Python을 기반으로 데이터 분석, 인공지능, 머신러닝 등의 개발에 필요한 패키지와 가상환경을 관리할 수 있는 배포판입니다. 실제 환경과 패키지를 관리하는 도구는 Conda입니다.
내 컴퓨터
Anaconda / Conda

base

Python 3.14
기본 라이브러리

py311

Python 3.11
pyfiglet, pandas

bucheon

Python 3.11
numpy, 기타 패키지


가상환경별로 Python 버전과 라이브러리를 독립적으로 관리하는 예시
가상환경을 사용하면 하나의 컴퓨터에서도 프로젝트마다 서로 다른 Python 버전과 라이브러리를 사용할 수 있습니다.
용어	의미
Anaconda	Python 기반 개발환경을 제공하는 배포판
Conda	가상환경 및 패키지 관리 도구
가상환경	프로젝트별로 분리된 개발환경
라이브러리	특정 기능을 사용할 수 있도록 만들어진 코드 묶음
pip	Python 패키지 설치 및 관리 도구
의존성	프로그램 실행에 필요한 외부 패키지 등의 구성 요소
base	Conda의 기본 가상환경

3. Anaconda 설치 및 확인
conda --version
conda info
python --version


명령어	기능
conda --version	Conda 버전 확인
conda info	Conda 설치 경로 및 환경 정보 확인
python --version	현재 사용 중인 Python 버전 확인

PowerShell에서 가상환경 활성화가 정상적으로 작동하지 않는다면 다음 명령어를 사용합니다.
conda init powershell


이후 PowerShell을 재실행합니다.
4. 가상환경 생성 및 관리 ★
가장 중요하게 익혀야 하는 부분입니다.
가상환경 생성
conda create -n bucheon python=3.11


- create : 생성
- -n : 가상환경 이름 지정
- bucheon : 가상환경 이름
- python=3.11 : Python 버전 지정
가상환경 관리 명령어
명령어	기능
conda activate bucheon	가상환경 활성화
conda deactivate	가상환경 비활성화
conda env list	가상환경 목록 확인
conda env remove -n bucheon	가상환경 삭제
conda update conda	Conda 업데이트
conda clean --all	불필요한 캐시 정리

가상환경 사용 흐름가상환경 생성

conda create


가상환경 활성화

conda activate


라이브러리 설치 및 프로젝트 개발

pip install


가상환경 비활성화

conda deactivate


5. 라이브러리 설치 ★
가상환경을 활성화한 후 필요한 라이브러리를 설치합니다.
pip install pandas


pip 주요 명령어
명령어	기능
pip install pandas	라이브러리 설치
pip install numpy pandas	여러 라이브러리 설치
pip install pandas==2.2.3	특정 버전 설치
pip install --upgrade pandas	라이브러리 업데이트
pip list	설치된 라이브러리 목록 확인
pip install -r requirements.txt	파일에 기록된 패키지 일괄 설치

데이터 분석 및 AI 개발에서 자주 사용하는 라이브러리는 다음과 같습니다.
라이브러리	사용 목적
NumPy	배열 및 수치 연산
Pandas	데이터 가공 및 분석
Matplotlib	데이터 시각화
Scikit-learn	머신러닝
Pyfiglet	텍스트를 ASCII 문자 그림으로 표현

6. 가상환경 내보내기 및 공유 ★
팀 프로젝트를 진행할 때 개발환경의 차이로 발생하는 오류를 줄이기 위해 사용합니다.
환경 내보내기
conda env export > environment.yml


환경 복원
conda env create -f environment.yml


개발자 A
Python 3.11라이브러리 설치 완료
environment.yml
환경 정보 저장
개발자 B
개발환경 복원패키지 일괄 설치


Python 버전, 가상환경 이름, 설치된 패키지 등의 정보를 파일로 저장할 수 있습니다. 단, 운영체제나 패키지 설치 방식에 따라 완전히 동일하게 복원되지 않을 수도 있습니다.
7. 의존성 추출
pip freeze
현재 환경에 설치된 Python 패키지와 버전 정보를 출력합니다.
pip freeze


파일로 저장하는 방법입니다.
pip freeze > requirements.txt


pipreqs
프로젝트의 소스코드를 분석하여 사용하고 있는 패키지를 중심으로 의존성 목록을 생성합니다.
pip install pipreqs


pipreqs --force --savepath=requirements.txt .


세 가지 환경 공유 방식의 차이
구분	conda env export	pip freeze	pipreqs
저장 파일	environment.yml	requirements.txt	requirements.txt
Python 버전 정보	포함 가능	미포함	미포함
가상환경 이름	포함	미포함	미포함
설치된 패키지 목록	포함	포함	코드 분석 기반
불필요한 패키지	포함 가능	포함 가능	상대적으로 적음
주요 목적	개발환경 복원	패키지 공유	프로젝트 의존성 추출

8. 반드시 기억해야 하는 핵심 명령어
가상환경 생성

conda create -n py311 python=3.11



가상환경 활성화

conda activate py311



가상환경 비활성화

conda deactivate



가상환경 목록 조회

conda env list



Python 버전 확인

python --version



라이브러리 설치

pip install 패키지명



라이브러리 목록 조회

pip list



가상환경 내보내기

conda env export > env.yml



가상환경 복원

conda env create -f env.yml



패키지 목록 저장

pip freeze > requirements.txt



패키지 목록 일괄 설치

pip install -r requirements.txt



9. 학습 중요도
학습 항목	중요도
가상환경의 개념과 사용 이유	★★★★★
가상환경 생성 및 활성화	★★★★★
pip 라이브러리 설치	★★★★★
environment.yml 생성 및 복원	★★★★★
requirements.txt 생성 및 설치	★★★★★
pip freeze와 pipreqs 차이	★★★★☆
Conda 업데이트 및 캐시 정리	★★☆☆☆