from add_task import add_task
from show_task import show_task
from delete_task import delete_task

tasks = []

while True:
    print("\n=== 할 일 관리 프로그램 ===")
    print("1. 할 일 추가")
    print("2. 할 일 목록")
    print("3. 할 일 삭제")
    print("4. 종료")

    choice = input("번호 선택: ")

    if choice == "1":
        add_task(tasks)
    elif choice == "2":
        show_task(tasks)
    elif choice == "3":
        delete_task(tasks)
    elif choice == "4":
        print("프로그램 종료")
        break
    else:
        print("잘못된 입력입니다.")
