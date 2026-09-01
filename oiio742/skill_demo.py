#分数等级评价skill
def score_grade_skill(score):
    if score>=90:
      grade="优秀"
    elif score>=80:
      grade="良好"
    elif score>=70:
      grade="中等"
    elif score>=60:
      grade="及格"
    else:
      grade="不及格"
    score_grade=f"分数{score},等级：{grade}"
    return score_grade
if __name__ == '__main__':
    score=score_grade_skill(77)
    print(score)
