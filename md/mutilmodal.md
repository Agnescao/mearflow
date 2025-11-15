![img.png](img.png) 不支持function call , qwen3支持函数调用
![img_1.png](img_1.png) 不仅仅支持 agent 

markdown pdf embedding to vector database
图片和文本是同一个向量空间中: 目的是为了any-to-any search (输入文本， 得到图片，输入图片，得到文本)
图片通过大模型提取特征得到文字， 然后文字再提取特征得到vector ()

通问千义-mutilmodal embedding model -supported jpg， png, bmp , video
gme-mutilmodel -qwen2-vl 11G 显存

markdown 解析之后就需要split to chunk
添加层级列表
嵌入模式：纯文本 or 纯图片  or 图片+ 文本 
混合嵌入： 文本+ 图片
得到一个混合向量 



