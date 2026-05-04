import streamlit as st
import pandas as pd
# python3 -m streamlit run 2_10_16진수.py

df=pd.read_csv('sixteen.csv')

st.title("2진수, 10진수, 16진수 변형")
st.header("수를 입력해 진수를 바꾸기!")
st.info("참고: 소수점이 있는 수나 음수를 입력하면 오류남!")

st.write("10진수 -> 2진수")
a=st.text_input("여기에 입력1: ")

if st.button("결과1"):
    if a=="" or not a.isdigit():
        st.error("에러! 다시 입력해 주세요.")
    two=[]
    next_num=int(a)
    while True:
        if next_num//2>0:
            two.append(str(next_num%2))
            next_num=next_num//2
        elif next_num//2==0:
            two.append(str(next_num%2))
            break
            
    two.reverse()
    r_r_final=""
    for xxx in two:
        r_r_final+=str(xxx)

    st.success(r_r_final)
    
    
st.write("2진수 -> 10진수")
b=st.text_input("여기에 입력2: ")
if st.button("결과2"):
    if b=="" or not b.isdigit():
        st.error("에러! 다시 입력해 주세요.")
    le=0
    le=len(str(int(b)))

    if le!=0:
        final=[]
        n=0
        for number in str(b)[::-1]: 
            if not n>=le:
                final.append(int(number)*2**n)
                n+=1
        for i in range(len(final)):
            final[i] = int(final[i])
        
        summ=sum(final)
        st.success(summ)
    elif le==0:
        st.success(0)

st.info("10진수와 16진수 변형")
st.dataframe(df)

st.write("10진수 -> 16진수")
c=st.text_input("여기에 입력3: ")
if st.button("결과3"):
    if c=="" or not c.isdigit():
        st.error("에러! 다시 입력해 주세요.")
    sixteen=[]
    next_num=int(c)
    while True:
        if next_num//16>0:
            sixteen.append(str(next_num%16))
            next_num=next_num//16
        elif next_num//16==0:
            sixteen.append(str(next_num%16))
            break
            
    sixteen.reverse()
    new_st=[]
    for qqq in sixteen:
        if int(qqq)==10:
            new_st.append("A")
        elif int(qqq)==11:
            new_st.append("B")
        elif int(qqq)==12:
            new_st.append("C")
        elif int(qqq)==13:
            new_st.append("D")
        elif int(qqq)==14:
            new_st.append("E")
        elif int(qqq)==15:
            new_st.append("F")
        else:
            new_st.append(qqq)
    r_r_final=""
    for xxx in new_st:
        r_r_final+=str(xxx)

    st.success(r_r_final)

st.write("16진수 -> 10진수")
d=st.text_input("여기에 입력4: ")
if st.button("결과4"):
    if d=="":
        st.error("에러! 다시 입력해 주세요.")
    le=0
    le=len(d)
    new_ten=[]
    if le!=0:
        w=list(d)
        for dd in range(len(w)):
            if isinstance(w[dd],str)==True:
                if w[dd]=="A":
                    new_ten.append(10)
                elif w[dd]=="B":
                    new_ten.append(11)
                elif w[dd]=="C":
                    new_ten.append(12)
                elif w[dd]=="D":
                    new_ten.append(13)
                elif w[dd]=="E":
                    new_ten.append(14)
                elif w[dd]=="F":
                    new_ten.append(15)
                else:
                    new_ten.append(w[dd])

        new_ten.reverse()
        final=[]
        n=0
        for number in new_ten: 
            if not n>=le:
                final.append(int(number)*16**n)
                n+=1
        for i in range(len(final)):
            final[i] = int(final[i])
        
        summ=sum(final)
        st.success(summ)
    elif le==0:
        st.success(0)