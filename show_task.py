def show_task(tasks):
    print("\n=== 할 일 목록 ===")

    if not tasks:
        print("등록된 할 일이 없습니다.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
