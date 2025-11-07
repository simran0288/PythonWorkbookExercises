def flatten(data):
    if not data:
        return []
    if isinstance(data[0],list):
        l1 = flatten(data[0])
        l2 = flatten(data[1:])
        return l1+l2
    if not isinstance(data[0],list):
        l1 = [data[0]]
        l2 = flatten(data[1:])
        return l1+l2
data = [[1,0,2], [2, 3], [4, [5, [6, 7]]], [[[8], 9], [10]]]
print(flatten(data))
        