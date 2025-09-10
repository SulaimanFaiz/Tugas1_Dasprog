s1, s2, s3 = (input().split())
l1, l2, l3 = len(s1),len(s2),len(s3)

if l1 < l2 > l3 or l1 > l2 < l3:
    print("Yeehaaw")
elif l1 < l2 < l3 or l1 > l2 > l3:
    print("Woohoohoo")
else:
    print("Hebwueh")