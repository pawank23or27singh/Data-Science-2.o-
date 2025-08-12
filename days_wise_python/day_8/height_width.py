import math
def paint_calc(height,width,cover):
    num_cans=(height*width)/cover
    round_num=math.ceil(num_cans)
    print(f"You'll need {round_num} cans of paint")
    test_h=int(input())
    test_h=int(input())
    coverage=5
    paint_calc(height=test_h,width=test_h,cover=coverage)