import json
import os

TODO_FILE = "todos.json"

def load_todos():
    """파일에서 TODO 리스트를 불러옵니다."""
    if os.path.exists(TODO_FILE):
        try:
            with open(TODO_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []

def save_todos(todos):
    """TODO 리스트를 파일에 저장합니다."""
    try:
        with open(TODO_FILE, 'w', encoding='utf-8') as f:
            json.dump(todos, f, ensure_ascii=False, indent=2)
    except UnicodeEncodeError:
        # 인코딩 문제 시 ASCII로 저장
        with open(TODO_FILE, 'w', encoding='utf-8') as f:
            json.dump(todos, f, ensure_ascii=True, indent=2)

def show_todos(todos):
    """TODO 리스트를 화면에 출력합니다."""
    if not todos:
        print("\n할 일이 없습니다!")
        return

    print("\n=== TODO 리스트 ===")
    for i, todo in enumerate(todos, 1):
        status = "✓" if todo['done'] else "□"
        print(f"{i}. [{status}] {todo['task']}")

def add_todo(todos):
    """새로운 TODO를 추가합니다."""
    task = input("\n추가할 할 일을 입력하세요: ").strip()
    if task:
        todos.append({"task": task, "done": False})
        save_todos(todos)
        print(f"'{task}'가 추가되었습니다.")
    else:
        print("할 일을 입력하지 않았습니다.")

def complete_todo(todos):
    """TODO를 완료 처리합니다."""
    show_todos(todos)
    if not todos:
        return

    try:
        index = int(input("\n완료한 할 일의 번호를 입력하세요: ")) - 1
        if 0 <= index < len(todos):
            todos[index]['done'] = True
            save_todos(todos)
            print(f"'{todos[index]['task']}'를 완료했습니다!")
        else:
            print("잘못된 번호입니다.")
    except ValueError:
        print("올바른 숫자를 입력해주세요.")

def delete_todo(todos):
    """TODO를 삭제합니다."""
    show_todos(todos)
    if not todos:
        return

    try:
        index = int(input("\n삭제할 할 일의 번호를 입력하세요: ")) - 1
        if 0 <= index < len(todos):
            deleted = todos.pop(index)
            save_todos(todos)
            print(f"'{deleted['task']}'가 삭제되었습니다.")
        else:
            print("잘못된 번호입니다.")
    except ValueError:
        print("올바른 숫자를 입력해주세요.")

def main():
    print("=== TODO 리스트 앱 ===")
    todos = load_todos()

    while True:
        print("\n--- 메뉴 ---")
        print("1. 할 일 목록 보기")
        print("2. 할 일 추가")
        print("3. 할 일 완료")
        print("4. 할 일 삭제")
        print("5. 종료")

        choice = input("\n선택하세요 (1-5): ")

        if choice == '1':
            show_todos(todos)
        elif choice == '2':
            add_todo(todos)
        elif choice == '3':
            complete_todo(todos)
        elif choice == '4':
            delete_todo(todos)
        elif choice == '5':
            print("프로그램을 종료합니다.")
            break
        else:
            print("1-5 사이의 숫자를 입력해주세요.")

if __name__ == "__main__":
    main()
