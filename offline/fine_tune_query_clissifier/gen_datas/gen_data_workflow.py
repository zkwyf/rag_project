from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from config import label_map
import json
from offline.fine_tune_query_clissifier.gen_datas.agents import \
    chat_message_agent,\
    general_knowledge_agent,\
    specific_knowledge_agent, \
    check_general_knowledge_agent
from my_tools.draw_graph import draw

class State(TypedDict):
    general_datas: list
    spcific_datas: list
    chat_datas: list
    total_datas: list

# 1. 初始化图
workflow = StateGraph(State)

# 装饰器，自动将节点添加到工作流
def node(func):
    node_name = func.__name__
    workflow.add_node(node_name, func)

@ node
def general(state: State):
    return {"general_datas": general_knowledge_agent.process()}

@ node
def check_general(state: State):
    ns = []
    for query in state["general_datas"]:
        print(query)
        flag = check_general_knowledge_agent.process(query["query"])
        query["label"] = label_map[flag]
        ns.append(query)
    return {"general_datas": ns}
@ node
def specific(state: State):
    return {"spcific_datas": specific_knowledge_agent.process()}

@ node
def chat(state: State):
    return {"chat_datas": chat_message_agent.process()}

@ node
def total(state: State):
    total_datas = state["general_datas"] + state["spcific_datas"] + state["chat_datas"]
    with open("total_datas.json", "w+", encoding="utf-8") as f:
        json.dump(total_datas, f, indent=4, ensure_ascii=False)
    return {"total_datas": total_datas}



workflow.add_edge(START, "general")
workflow.add_edge("general", "check_general")
workflow.add_edge(START, "specific")
workflow.add_edge(START, "chat")
workflow.add_edge(["check_general","specific","chat"], "total")
workflow.add_edge("total", END)


graph = workflow.compile()


draw(graph,"graph.html")

state = graph.invoke({}, print_mode='updates')














