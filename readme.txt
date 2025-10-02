안녕하세요. 심훈입니다.
git과 github에 대해서 조금 알아보고 새로운 repo를 생성했습니다.
혁주님께서 공유해주신 1_project.zip 압축을 풀어서 dev 브랜치에 넣어두겠습니다.
git/github 사용 시 필요한 내용들 공부 한 것 공유합니다.
틀린 내용이 있으면 수정해서 공유해주세요! 감사합니다.



1. 우선 여러분들은 원하시는 위치에 폴더를 하나 생성해주시고, vscode를 열어서 해당 폴더에 들어갑니다. (vscode를 사용하지 않으신다면 죄송합니다. 거기까진 모르겠습니다. ㅜㅜ)
vscode의 하단창 -> 터미널 -> + 버튼 옆 아래 화살표 -> git bash를 열어서
git clone https://github.com/DevCourse-DE7-1-4-Next-Level/NextLevel_KBO_project.git
을 입력합니다. (git init 안 해도 된다고 함.)
그러면 기본적으로 로컬에도 main 브랜치가 자동으로 생성된다고 합니다. git barnch를 입력하여 확인하면 main 브랜치가 있는 것을
확인하실 수 있을 겁니다. 이 로컬 main 브랜치는 원격 dev 브랜치(Github에 저장된 main 브랜치)와 연동됩니다.



2. git switch -c dev origin/dev
를 입력하여 dev 브랜치를 로컬에 생성하면서 자동으로 이동합니다.
이 때 원격 dev 브랜치(Github에 저장된 dev 브랜치)와 연동됩니다.



3. 연동을 시켜놓고 dev 브랜치에서
git branch --set-upstream-to=origin/dev dev
를 입력하면 앞으로 dev 브랜치에 한해서
git pull origin dev 혹은 git push origin push 이렇게 입력하지 않고,
git pull 혹은 git push 만 입력해도 자동으로 pull과 push가 이루어 진다고 하는데..
저희는 main과 dev에 push 할 때 오류는 없는지 항상 살펴야 하잖아요?
제 생각엔 굳이 필요하지 않은 작업 같습니다.



4. 이제 각자 개인 브랜치를 만들어야 합니다.
git switch dev 혹은 git checkout dev 를 입력하여 dev 브랜치로 이동합니다.
이후, git switch -c <개인브랜치명>   ex) git switch -c hoon
을 입력하면 로컬 브랜치가 생성됨과 동시에 해당 브랜치로 이동됩니다.
평소에 브랜치를 이동할 때에는
git switch <브랜치명> 혹은 git checkout <브랜치명> 으로 이동할 수 있습니다.



5. 각자 만드신 작업 브랜치에서 각자의 작업을 수행하시면 됩니다.
저를 기준으로 제가 저의 로컬 작업 브랜치인 hoon에서 작업했다고 가정하겠습니다.
작업을 수행하시다가 github에 저장해야겠다.. 하시면
---
git add .
git commit -m "어떤 작업을 하셨는지 여기에 코멘트를 작성하시면 됩니다."
git push origin hoon
---
를 입력하시면 됩니다.
작업 브랜치에서 최초로 push 했을 때, github 브랜치 목록에 hoon 이 생기게 됩니다.


5-1. main이나 dev는 제가 먼저 만들어둔 원격 브랜치이고 여러분들은 clone을 통해 repo를 가져오셨으므로,
여러분들 기준, 이미 main과 dev는 원격에 이미 존재하는 브랜치입니다.
따라서 git pull 이나 push를 단순화 시키려면 git branch --set-upstream-to=origin/dev dev 과 같은 복잡한
명령어를 작성했지만,
새로 만든 개인 작업 브랜치는 첫 push때 
git push -u origin 개인브랜치명 
을 입력하면 앞으로 git pull 혹은 git push만 입력해도 자동으로 Github에 있는 개인브랜치와
pull과 push가 이루어진다고 합니다. 이것도 굳이 필요할까 싶긴 합니다. (저도 정확히 이해한 건지는 모르겠습니다.)


아무튼 앞으로 작업을 수행하시면서 
---
git add .
git commit -m "어떤 작업을 하셨는지 여기에 코멘트를 작성하시면 됩니다."
git push origin hoon
---
로 github 개인작업 브랜치에 저장하시면 됩니다.



6. 그러다가, 저희의 작업물을 중간중간 취합하게 될겁니다.
---
git add .
git commit -m "작업 내용 작성"
git push -u origin 개인브랜치명
---
후 GitHub에서 PR(Pull Request)를 생성하시면 됩니다.
---
브라우저에서 GitHub repo 접속
Compare & pull request 버튼 클릭
Base branch = dev 인지 확인
Compare branch = 개인브랜치명 인지 확인
PR 제목, 내용 작성 후 Create Pull Request
---
하시면 됩니다. 팀원들의 리뷰 후에 merge 승인 시 dev 브랜치에 작업한 개인 브랜치 내용이 반영됩니다.



7. 이제 github의 dev 브랜치 즉, 원격 dev 브랜치는 새로운 내용이 업데이트 되었습니다.
이것을 여러분들 각자의 로컬 dev 브랜치에 최신화 해야합니다.

git switch dev 혹은 git checkout dev 를 통해 로컬 dev 브랜치로 이동,
git pull origin dev 를 입력해 로컬 dev 브랜치에 내용이 최신화합니다.



8. 로컬 dev 브랜치에 반영된 내용을 확인하고 이 내용을 또 여러분 개인 브랜치에 merge 하여작업을 이어나가셔야 할겁니다.
---
git switch 개인브랜치명
git merge dev
---
를 통해서 dev 브랜치의 최신 커밋 내용이 개인 브랜치로 병합되게 만듭니다.



9. 마지막으로 개인 브랜치에서 작업하다가 원격 개인 브랜치로 push 하고 pull request를 생성하시기 전에
원격 dev 브랜치의 내용을 pull 하여 오류가 없는지 확인하는 과정을 개발자들은 거친다고 합니다.
즉, 6번의 내용을 수행하시기 전에,
---
git switch dev              # dev 브랜치로 이동
git pull origin dev         # 원격 dev 최신 내용 pull
git switch 개인브랜치명      # 개인 브랜치로 이동
git merge dev               # 원격 dev 최신 내용 병합
---
을 합니다. 그러고 나서 문제가 없다면 상관 없지만, 충돌(conflict)이 일어나면 Git이 표시해 준답니다.
충돌이 있는 파일을 확인하고 필요한 부분을 수동으로 수정하면 됩니다.

---
git add <충돌해결파일>   (git add . 은 모든 변경 파일을 저장 준비 시키는 것.)
git commit
git push -u origin 개인브랜치명
---
입력해서 원격 개인 브랜치에 push 하고 GitHub에서 PR(Pull Request)를 생성하시면 됩니다.
이후는 6번 과정과 동일합니다.



추가. (팁이나 추가로 알게된 사항이 있으면 추가하겠습니다.)
git branch : 로컬에 있는 branch 목록을 보여줌
git branch -r : 원격(Github)에 있는 branch 목록을 보여줌

git switch 브랜치명  //  git checkout 브랜치명 : 모두 브랜치를 이동하나, github 공식 문서에서 브랜치 이동 시 switch 사용을 권장함.
이유는 여러가지가 있던데 궁금하시면 gpt에게..