# 단계별 안내

## 1. GitHub 가입

https://github.com/signup 에서 무료 개인 계정을 만든다. 지원되는 소셜 로그인도 사용할 수 있다.
사용자가 공식 화면에서 이메일 인증을 마치고 프로필 주소의 영문 사용자 이름을 확인한다.
표시 이름과 사용자 이름을 구분한다. 이미 계정이 있으면 로그인부터 이어간다.

## 2. 새 저장소

https://github.com/new 에서 Owner를 확인하고 프로젝트 이름을 정한다.
무료 개인 실습은 Public으로 만들고 Add README를 켜 첫 기록·기본 브랜치를 만든다.
실제 기본 브랜치 이름을 확인한다. main이라는 이름은 예시이며 계정 설정에 따라 다를 수 있다.
Public 파일과 커밋 기록은 누구나 볼 수 있으므로 공개할 파일만 넣는다.

## 3. 첫 파일

처음에는 동봉 example이나 도우미에서 만든 index.html 한 파일로 시작한다.
Add file → Upload files에서 올리고 ‘첫 사이트 추가’처럼 변경 설명을 적어 Commit changes한다.
개인 새 실습에서는 공개할 기본 브랜치에 기록한다. 보호된 브랜치는 정상 제안·병합 절차를 따른다.
README.md와 나란히 있는 index.html을 열어 실제 내용·대소문자·확장자를 확인한다.
ZIP이면 먼저 압축을 풀고, 여러 파일은 폴더 관계를 유지한다.

## 4. Pages

저장소 Settings → Pages → Build and deployment에서 다음을 확인한다.

- Source: Deploy from a branch.
- Branch: 실제 사이트 파일이 있는 브랜치. 예시는 main.
- Folder: /(root). /docs를 선택했다면 index.html도 그 안의 맨 위에 있어야 한다.
- Save 후 Actions의 pages build and deployment 진행 상태를 본다.

이 선택을 저장한 것과 배포 완료는 구분한다. 공식 문서상 변경 반영은 최대 10분 걸릴 수 있다.
실제 화면의 Visit site 주소를 가장 우선한다.

## 5. 주소

가상의 아이디 hello-maker와 저장소 my-first-site의 예시다.

- 보관하는 곳: https://github.com/hello-maker/my-first-site
- 방문할 곳: https://hello-maker.github.io/my-first-site/
- 저장소 자체가 hello-maker.github.io이면: https://hello-maker.github.io/

예시 링크는 실제 배포의 증거가 아니다. 사용자 저장소 이름을 그대로 반영하고, 실제 GitHub가 알려준 주소와 대조한다.
로그아웃/시크릿 창에서도 제목·스타일·핵심 버튼이 보이는지 확인한다.

## 6. 수정과 기록

index.html의 Edit에서 제목 한 단어만 바꾸고 변경 설명과 함께 커밋한다.
배포 완료 뒤 같은 주소를 새로 열어 바뀐 문구를 확인한다. 필요하면 강력 새로고침한다.
History에서 이전·새 커밋을 비교한다. 잘못된 문구는 이전 내용을 참고해 새 커밋으로 고친다.
이전 작업을 지우거나 커밋 이력을 다시 쓰는 방식은 이 초보 실습에서 사용하지 않는다.

## 공식 근거 · 2026-11-29 확인

- 가입: https://docs.github.com/en/account-and-profile/how-tos/account-management/creating-an-account-on-github
- Git 스냅샷: https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F
- Pages의 역할·주소: https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages
- 첫 사이트: https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
- 공개할 브랜치·폴더: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

실행 시 공식 화면·조건이 바뀌었으면 최신 문서를 확인하고 해당 단계만 갱신한다.
