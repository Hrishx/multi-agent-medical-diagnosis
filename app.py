from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class patientstate(TypedDict):
    patient_name: str
    physician_notes: str
    cardiologist_notes: str
    surgeon_notes: str


def physician_node(state: patientstate) -> dict:
    print("General Physician examining : ", state["patient_name"])

    notes = "Patient reposrt chest pain and shortness of breath. Heart rate elevated."
    return {"physician_notes": notes}


def cardiologist_node(state: patientstate) -> dict:
    print("Cardiologist Reading Physician notes : ", state["physician_notes"])
    notes = "Angiography completed. Significant arterial blockage detected. Surgery strongly recommended"
    return {"cardiologist_notes": notes}


def surgeon_node(state: patientstate) -> dict:
    print("Surgeon Reading Physician notes :", state["physician_notes"])
    print("Surgeon Reading Cardiologist notes :", state["cardiologist_notes"])
    notes = "Bypass surgery (CABG) scheduled"
    return {"surgeon_notes": notes}


# Graph

builder = StateGraph(patientstate)

# nodes
builder.add_node("physician", physician_node)
builder.add_node("cardiologist", cardiologist_node)
builder.add_node("surgeon", surgeon_node)

# edges
builder.add_edge(START, "physician")
builder.add_edge("physician", "cardiologist")
builder.add_edge("cardiologist", "surgeon")
builder.add_edge("surgeon", END)

graph = builder.compile()


intial_state: patientstate = {
    "patient_name": "Mukesh",
    "physician_notes": "",
    "cardiologist_notes": "",
    "surgeon_notes": "",
}

final_state = graph.invoke(intial_state)

print(final_state)
