def delete_task(tasks):
    if not tasks:
        print("삭제할 할 일이 없습니다.")
        return

    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")

    try:
        number = int(input("삭제할 번호: "))
        if 1 <= number <= len(tasks):
            tasks.pop(number - 1)
            print("삭제되었습니다.")
        else:
            print("잘못된 번호입니다.")
    except ValueError:
        print("숫자를 입력하세요.")
