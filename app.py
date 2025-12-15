from flask import Flask, render_template, request, redirect
from datetime import datetime

app = Flask(__name__)

# データ構造を進化させます
# [{"id": 0, "title": "買い物", "done": False}, ...] という形にします
todo_list = []
next_id = 0  # タスクに割り振る管理番号

@app.route('/')
def index():
    # 今日の日付を取得して「〇月〇日」という形にする
    now = datetime.now()
    today_date = f"{now.month}月{now.day}日"

    # 画面（HTML）に today_date を渡す
    return render_template('index.html', tasks=todo_list, today=today_date)


@app.route('/add', methods=['POST'])
def add_task():
    global next_id
    title = request.form['content']
    
    # 詳しい情報（ID、タイトル、完了状態）をセットで登録
    new_task = {
        "id": next_id,
        "title": title,
        "done": False
    }
    todo_list.append(new_task)
    next_id += 1
    return redirect('/')

# 削除機能
@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    global todo_list
    # 指定されたID以外のタスクだけを残す（＝削除）
    todo_list = [task for task in todo_list if task['id'] != task_id]
    return redirect('/')

# 完了/未完了の切り替え機能
@app.route('/toggle/<int:task_id>')
def toggle_task(task_id):
    for task in todo_list:
        if task['id'] == task_id:
            # 状態を反転させる（TrueならFalseへ、FalseならTrueへ）
            task['done'] = not task['done']
            break
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
    