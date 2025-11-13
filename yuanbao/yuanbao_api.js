var new_chat_id = ""
// 创建 XMLHttpRequest 对象
let xhr = new XMLHttpRequest();

// 配置请求方法和 URL
xhr.open('POST', 'https://yuanbao.tencent.com/api/user/agent/conversation/create', true);

// 设置请求头（指定发送数据格式为 JSON）
xhr.setRequestHeader('Content-Type', 'application/json');

// 设置响应回调函数（处理响应）
xhr.onload = function() {
  if (xhr.status >= 200 && xhr.status < 300) {
    console.log('请求成功:', xhr.responseText);  // 处理响应数据
    new_chat_id = JSON.parse(xhr.responseText).id
      xhr.open('POST', `https://yuanbao.tencent.com/api/chat/${new_chat_id}`, true);

// 设置请求头（指定发送数据格式为 JSON）
xhr.setRequestHeader('Content-Type', 'application/json');

// 设置响应回调函数（处理响应）
xhr.onload = function() {
  if (xhr.status >= 200 && xhr.status < 300) {
    console.log('请求成功:', xhr.responseText);  // 处理响应数据
  } else {
    console.error('请求失败:', xhr.status, xhr.statusText);  // 处理错误
  }
};

// 处理请求错误（例如网络错误）
xhr.onerror = function() {
  console.error('请求失败:', xhr.statusText);
};

// 创建请求体（发送 JSON 数据）
data = JSON.stringify({"model":"gpt_175B_0404","prompt":"中文测试","plugin":"Adaptive","displayPrompt":"中文测试","displayPromptType":1,"options":{"imageIntention":{"needIntentionModel":true,"backendUpdateFlag":2,"intentionStatus":true}},"multimedia":[],"agentId":"naQivTmsDa","supportHint":1,"extReportParams":null,"isAtomInput":false,"version":"v2","chatModelId":"hunyuan_gpt_175B_0404","chatModelExtInfo":"{\"modelId\":\"hunyuan_gpt_175B_0404\",\"subModelId\":\"\",\"supportFunctions\":{\"internetSearch\":\"closeInternetSearch\"}}","applicationIdList":[],"supportFunctions":["closeInternetSearch"]});

// 发送请求
xhr.send(data);
  } else {
    console.error('请求失败:', xhr.status, xhr.statusText);  // 处理错误
  }
};

// 处理请求错误（例如网络错误）
xhr.onerror = function() {
  console.error('请求失败:', xhr.statusText);
};

// 创建请求体（发送 JSON 数据）
let data = JSON.stringify({
   agentId: "naQivTmsDa"
});

// 发送请求
xhr.send(data);

