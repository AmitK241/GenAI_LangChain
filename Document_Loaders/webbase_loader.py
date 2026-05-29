from langchain_community.document_loaders import WebBaseLoader

url = 'https://www.amazon.in/AVVATAR-NITRO-Malai-Creatine-Monohydrate/dp/B09Y5DN7QV/ref=pd_rhf_gw_s_pd_sbs_rvi_d_sccl_1_3/257-5301364-9239948?pd_rd_w=3xWOU&content-id=amzn1.sym.ed04a9b6-f1e8-467f-8e81-e050db1b5151&pf_rd_p=ed04a9b6-f1e8-467f-8e81-e050db1b5151&pf_rd_r=S7DQ5BGBV6YVWWGN34ZQ&pd_rd_wg=RUT8X&pd_rd_r=d745f739-23a8-4880-84c6-548c24c9a7af&pd_rd_i=B09Y5DN7QV&th=1'
loader = WebBaseLoader(url)

docs = loader.load()

print(docs[0].page_content)