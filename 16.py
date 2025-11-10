'''
16)Construct an expression tree from the given prefix expression, e.g., +--a*bc/def, traverse 
it using post-order traversal (non-recursive), and then delete the entire tree.
'''
def is_op(c):
    return c in "+-*/"

def construct(prefix):
    s = []
    for ch in prefix[::-1]:   # reverse prefix
        if not is_op(ch):
            s.append([ch, None, None])   # [value, left, right]
        else:
            left = s.pop()
            right = s.pop()
            s.append([ch, left, right])
    return s[0]

def postorder(root):
    if not root:
        return
    stack1 = [root]
    stack2 = []
    while stack1:
        node = stack1.pop()
        stack2.append(node)
        if node[1]:
            stack1.append(node[1])
        if node[2]:
            stack1.append(node[2])
    print("Postorder Traversal:", end=" ")
    while stack2:
        print(stack2.pop()[0], end=" ")
    print()

def delete_tree(root):
    root.clear()
    print("Tree deleted.")

# Example
expr = "+--a*bc/def"
root = construct(expr)
postorder(root)
delete_tree(root)
