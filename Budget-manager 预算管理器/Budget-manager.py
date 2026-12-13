import os

FILE_NAME = "budget.txt"

def add_record(typ, amount, note):
    with open(FILE_NAME, "a", encoding="utf-8") as f:
        f.write(f"{typ},{amount},{note}\n")

def show_budget():
    income = 0.0
    expend = 0.0
    if not os.path.exists(FILE_NAME):
        print("暂无记录")
        return
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        for line in f:
            t, val, msg = line.strip().split(",")
            val = float(val)
            if t == "收入":
                income += val
            else:
                expend += val
    print(f"总收入：{income:.2f}")
    print(f"总支出：{expend:.2f}")
    print(f"结余：{income - expend:.2f}")

if __name__ == "__main__":
    while True:
        print("\n1.添加收入  2.添加支出  3.查看预算  4.退出")
        choice = input("选择：")
        if choice == "1":
            add_record("收入", float(input("金额：")), input("备注："))
        elif choice == "2":
            add_record("支出", float(input("金额：")), input("备注："))
        elif choice == "3":
            show_budget()
        elif choice == "4":
            break
