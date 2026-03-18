# flow.py

from pocketflow import Flow
from yt_model.nodes import UserInputNode


def build_flow():
    return Flow(start=UserInputNode())
