from tools import research, generate, roi
if __name__=='__main__':
    print(roi(20,3,50,30000))
    print(generate('Acme',research('Acme')['profile'],20,3,50,30000))
