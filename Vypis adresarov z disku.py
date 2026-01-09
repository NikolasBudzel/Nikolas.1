#kniznica ktora
#-\
#-Doc
#--Images
#---...
#--...

import os

def prechadzac(path, depth=0):
    try:
        for item in os.listdir(path):
            if os.path.isdir(path+'\\'+item):
                print('-'*depth,item)
                prechadzac(path+'\\'+item, depth+1)
    except:
        pass
        # else:
        #     print('-'*depth,item)

prechadzac('D:\\')