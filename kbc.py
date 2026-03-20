import time
wel = "WELCOME TO KBC!"
print(wel)
time.sleep(2)
print("First Question!")
ques = ["1. Which planet is named Red Planet?\nA. Mars\nB. Earth","2.Who is the founder of Microsoft?\nA.Bill Gates\nB.Mark",
        "3. What is 9X9?\nA. 72\nB.81","4. Who is the Prime Minister of Bangladesh?\nA. Dr. Shafiqur Rahaman\nB. Tareque Rahman ",
        "5. Is the world flat or sphere?\nA. Sphere\nB. Flat","6. Who is Abraham Lincon?\nA. First President of America\nB. A Bussnessman",
        "7. Who is Neil Amstrong?\nA. An Astronaut\nB. A Gov Job Holder "
        ]
ans = ["a".upper().lower(),"a".upper().lower(),"b".upper().lower(),"b".upper().lower(),"a".lower().upper(),
"a".upper().lower(),"a".upper().lower()]

price = [100,1000,2000,3000,1000,200,10000]
defaultMoney = 0

for i in range(len(ques)):
    print(f"Question:\n{ques[i]}")
    reply = (input("Enter the Answer: "))
    if reply==ans[i]:
        print(f"Correct Answer!You won {price[i]}tk")
        defaultMoney += price[i]
    else:
        print("Wrong Answer!")    
print(f"You Earned {defaultMoney} Tk!")        