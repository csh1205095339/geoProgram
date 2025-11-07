{"scenario": "SCENARIO_K2",
 "message": {"role": "user", "blocks": [{"message_id": "", "text": {"content": "æµè¯èç½æç´¢"}}],
             "scenario": "SCENARIO_K2"}, "options": {"thinking": False}}
# -------------------------------不联网模式 不深度模式

{"scenario": "SCENARIO_K2", "tools": [{"type": "TOOL_TYPE_SEARCH", "search": {}}],
 "message": {"role": "user", "blocks": [{"message_id": "", "text": {"content": "èç½æµè¯"}}],
             "scenario": "SCENARIO_K2"}, "options": {"thinking": False}}
# -------------------------------只联网模式

{"scenario": "SCENARIO_DEEP_RESEARCH",
  "message": {"role": "user", "blocks": [{"message_id": "", "text": {"content": "æµè¯"}}],
              "scenario": "SCENARIO_DEEP_RESEARCH"}, "options": {"thinking": False}}
# -------------------------------只深度模式
