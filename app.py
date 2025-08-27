import logging
import time
from flask import Flask, request, jsonify
from flask_cors import CORS
from functools import wraps
import requests
import os
from dotenv import load_dotenv
from flask_jwt_extended import JWTManager, jwt_required, create_access_token

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 加载环境变量
load_dotenv()

app = Flask(__name__)
CORS(app)  # 允许跨域请求

# JWT配置
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'your-default-jwt-secret-key')
jwt = JWTManager(app)

# 获取 API 密钥
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', 'YOUR_GEMINI_API_KEY')

# 简单的API使用限制（实际项目中可能需要更复杂的实现，如使用Redis）
api_usage = {}
API_LIMIT = 100  # 每分钟最多调用次数
API_WINDOW = 60  # 时间窗口（秒）

def rate_limit(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        client_ip = request.remote_addr
        current_time = time.time()
        
        # 清除过期记录
        if client_ip in api_usage:
            api_usage[client_ip] = [t for t in api_usage[client_ip] if current_time - t < API_WINDOW]
        else:
            api_usage[client_ip] = []
        
        # 检查是否超过限制
        if len(api_usage[client_ip]) >= API_LIMIT:
            return jsonify({
                "success": False,
                "message": "API调用频率超过限制"
            }), 429
        
        # 记录本次调用
        api_usage[client_ip].append(current_time)
        
        return func(*args, **kwargs)
    return wrapper

@app.route('/')
def home():
    return jsonify({"message": "AI小说创作助手后端API", "status": "running"})

@app.route('/api/generate', methods=['POST'])
@jwt_required()
@rate_limit
def generate_content():
    try:
        data = request.json
        
        # 输入验证
        if not data:
            return jsonify({
                "success": False,
                "message": "请求体不能为空"
            }), 400
        
        prompt = data.get('prompt', '')
        context = data.get('context', '')
        title = data.get('title', '')
        main_model = data.get('main_model', 'gemini')
        preprocess_model = data.get('preprocess_model', 'gemini')
        
        # 验证必要参数
        if not prompt:
            return jsonify({
                "success": False,
                "message": "缺少必要的prompt参数"
            }), 400
        
        # 记录日志
        logger.info(f"生成内容请求 - 标题: {title}, 模型: {main_model}")
        
        # 这里可以添加预处理逻辑
        # 例如：使用 preprocess_model 处理 prompt
        
        # 调用 Gemini API 生成内容
        if main_model == 'gemini':
            headers = {
                'Content-Type': 'application/json',
                'x-goog-api-key': GEMINI_API_KEY
            }
            
            # 构建请求体
            payload = {
                "contents": [
                    {
                        "parts": [
                            {
                                "text": f"小说标题: {title}\n\n上下文: {context}\n\n提示: {prompt}\n\n请根据以上信息继续创作小说内容:"
                            }
                        ]
                    }
                ]
            }
            
            response = requests.post(
                f'https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent',
                headers=headers,
                json=payload
            )
            
            if response.status_code == 200:
                result = response.json()
                generated_text = result['candidates'][0]['content']['parts'][0]['text']
                logger.info("内容生成成功")
                return jsonify({
                    "success": True,
                    "content": generated_text
                })
            else:
                logger.error(f"API请求失败: {response.status_code}")
                return jsonify({
                    "success": False,
                    "message": f"API请求失败: {response.status_code}"
                }), 400
        else:
            # 这里可以添加其他模型的处理逻辑
            return jsonify({
                "success": False,
                "message": "暂不支持该模型"
            }), 400
            
    except Exception as e:
        logger.error(f"服务器错误: {str(e)}")
        return jsonify({
            "success": False,
            "message": f"服务器错误: {str(e)}"
        }), 500

@app.route('/api/batch-generate', methods=['POST'])
@jwt_required()
@rate_limit
def batch_generate():
    try:
        data = request.json
        
        # 输入验证
        if not data:
            return jsonify({
                "success": False,
                "message": "请求体不能为空"
            }), 400
        
        project_id = data.get('project_id', '')
        chapter_count = int(data.get('chapter_count', 1))
        base_title = data.get('base_title', '第X章')
        prompt = data.get('prompt', '')
        main_model = data.get('main_model', 'gemini')
        word_count = int(data.get('word_count', 1000))
        
        # 验证必要参数
        if not project_id:
            return jsonify({
                "success": False,
                "message": "缺少必要的project_id参数"
            }), 400
        
        if chapter_count <= 0 or chapter_count > 100:
            return jsonify({
                "success": False,
                "message": "章节数量必须在1-100之间"
            }), 400
        
        if word_count <= 0 or word_count > 10000:
            return jsonify({
                "success": False,
                "message": "每章字数必须在1-10000之间"
            }), 400
        
        # 记录日志
        logger.info(f"批量生成请求 - 项目ID: {project_id}, 章节数量: {chapter_count}")
        
        chapters = []
        
        # 生成章节内容
        for i in range(chapter_count):
            # 构造章节标题
            chapter_title = base_title.replace('X', str(i+1))
            
            # 调用Gemini API生成内容
            headers = {
                'Content-Type': 'application/json',
                'x-goog-api-key': GEMINI_API_KEY
            }
            
            # 构建请求体，包含章节标题和提示词
            payload = {
                "contents": [
                    {
                        "parts": [
                            {
                                "text": f"请创作小说章节，标题：{chapter_title}，要求：{prompt}，字数：{word_count}字左右。"
                            }
                        ]
                    }
                ]
            }
            
            response = requests.post(
                f'https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent',
                headers=headers,
                json=payload
            )
            
            if response.status_code == 200:
                result = response.json()
                generated_text = result['candidates'][0]['content']['parts'][0]['text']
                
                # 构造章节数据
                chapter_data = {
                    "id": f"chapter-{i+1}",
                    "title": chapter_title,
                    "content": generated_text,
                    "word_count": len(generated_text)
                }
                
                chapters.append(chapter_data)
                
                # 进度反馈日志
                logger.info(f"章节生成进度: {i+1}/{chapter_count}")
            else:
                # 如果API调用失败，返回错误信息
                logger.error(f"API请求失败: {response.status_code}")
                return jsonify({
                    "success": False,
                    "message": f"API请求失败: {response.status_code}"
                }), 400
        
        logger.info("批量生成完成")
        return jsonify({
            "success": True,
            "chapters": chapters
        })
        
    except Exception as e:
        logger.error(f"批量生成失败: {str(e)}")
        return jsonify({
            "success": False,
            "message": f"批量生成失败: {str(e)}"
        }), 500

@app.route('/api/save-chapter', methods=['POST'])
@rate_limit
def save_chapter():
    try:
        data = request.json
        
        # 输入验证
        if not data:
            return jsonify({
                "success": False,
                "message": "请求体不能为空"
            }), 400
        
        title = data.get('title', '')
        content = data.get('content', '')
        project_id = data.get('project_id', '')
        chapter_id = data.get('chapter_id', '')
        
        # 验证必要参数
        if not title or not content or not project_id or not chapter_id:
            return jsonify({
                "success": False,
                "message": "缺少必要的参数"
            }), 400
        
        # 记录日志
        logger.info(f"保存章节 - 项目ID: {project_id}, 章节ID: {chapter_id}")
        
        # 创建项目目录（如果不存在）
        project_dir = os.path.join('projects', project_id)
        os.makedirs(project_dir, exist_ok=True)
        
        # 保存章节内容到Markdown文件
        chapter_filename = f"{chapter_id}.md"
        chapter_path = os.path.join(project_dir, chapter_filename)
        
        with open(chapter_path, 'w', encoding='utf-8') as f:
            f.write(f"# {title}\n\n{content}")
        
        logger.info("章节保存成功")
        return jsonify({
            "success": True,
            "message": "章节保存成功"
        })
        
    except Exception as e:
        logger.error(f"保存失败: {str(e)}")
        return jsonify({
            "success": False,
            "message": f"保存失败: {str(e)}"
        }), 500

@app.route('/api/generate-plot-outline', methods=['POST'])
@rate_limit
def generate_plot_outline():
    try:
        data = request.json
        
        # 输入验证
        if not data:
            return jsonify({
                "success": False,
                "message": "请求体不能为空"
            }), 400
        
        genre = data.get('genre', '')
        theme = data.get('theme', '')
        target_length = data.get('target_length', 0)
        
        # 验证必要参数
        if not genre or not theme or target_length <= 0:
            return jsonify({
                "success": False,
                "message": "缺少必要的参数"
            }), 400
        
        # 记录日志
        logger.info(f"生成情节大纲 - 类型: {genre}, 主题: {theme}, 目标字数: {target_length}")
        
        # 调用 Gemini API 生成情节大纲
        headers = {
            'Content-Type': 'application/json',
            'x-goog-api-key': GEMINI_API_KEY
        }
        
        prompt = f"""
        生成一部{genre}类型的小说大纲，主题是{theme}，目标字数为{target_length}字。
        请提供包含以下内容的详细大纲：
        1. 主要情节线
        2. 关键转折点
        3. 角色发展弧线
        4. 高潮和结局
        """
        
        payload = {
            "contents": [
                {
                    "parts": [
                        {
                            "text": prompt
                        }
                    ]
                }
            ]
        }
        
        response = requests.post(
            f'https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent',
            headers=headers,
            json=payload
        )
        
        if response.status_code == 200:
            result = response.json()
            outline = result['candidates'][0]['content']['parts'][0]['text']
            logger.info("情节大纲生成成功")
            return jsonify({
                "success": True,
                "outline": outline
            })
        else:
            logger.error(f"API请求失败: {response.status_code}")
            return jsonify({
                "success": False,
                "message": f"API请求失败: {response.status_code}"
            }), 400
            
    except Exception as e:
        logger.error(f"服务器错误: {str(e)}")
        return jsonify({
            "success": False,
            "message": f"服务器错误: {str(e)}"
        }), 500

@app.route('/api/generate-character-relations', methods=['POST'])
@rate_limit
def generate_character_relations():
    try:
        data = request.json
        
        # 输入验证
        if not data:
            return jsonify({
                "success": False,
                "message": "请求体不能为空"
            }), 400
        
        project_id = data.get('project_id', '')
        characters = data.get('characters', [])
        
        # 验证必要参数
        if not project_id or not characters:
            return jsonify({
                "success": False,
                "message": "缺少必要的参数"
            }), 400
        
        # 记录日志
        logger.info(f"生成角色关系图谱 - 项目ID: {project_id}")
        
        relations = []
        
        # 为每对角色生成关系
        for i, char1 in enumerate(characters):
            for j, char2 in enumerate(characters):
                if i != j:
                    # 调用AI分析角色关系
                    headers = {
                        'Content-Type': 'application/json',
                        'x-goog-api-key': GEMINI_API_KEY
                    }
                    
                    prompt = f"""
                    分析以下两个角色之间的关系：
                    角色1：{char1['name']} - {char1.get('description', '')}
                    角色2：{char2['name']} - {char2.get('description', '')}
                    
                    请简要描述他们之间的关系类型（如朋友、敌人、师徒等）和关系强度（1-10）。
                    """
                    
                    payload = {
                        "contents": [
                            {
                                "parts": [
                                    {
                                        "text": prompt
                                    }
                                ]
                            }
                        ]
                    }
                    
                    response = requests.post(
                        f'https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent',
                        headers=headers,
                        json=payload
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        relation_text = result['candidates'][0]['content']['parts'][0]['text']
                        
                        relations.append({
                            "source": char1['name'],
                            "target": char2['name'],
                            "relation": relation_text
                        })
        
        logger.info("角色关系图谱生成成功")
        return jsonify({
            "success": True,
            "relations": relations
        })
        
    except Exception as e:
        logger.error(f"服务器错误: {str(e)}")
        return jsonify({
            "success": False,
            "message": f"服务器错误: {str(e)}"
        }), 500

@app.route('/api/writing-analytics', methods=['GET'])
def get_writing_analytics():
    try:
        project_id = request.args.get('project_id', '')
        days = int(request.args.get('days', 30))
        
        # 验证必要参数
        if not project_id:
            return jsonify({
                "success": False,
                "message": "缺少必要的project_id参数"
            }), 400
        
        # 这里应该从数据库获取实际数据
        # 为演示目的，我们返回模拟数据
        
        # 模拟每日字数统计
        daily_word_count = []
        for i in range(days):
            daily_word_count.append({
                "date": f"2023-05-{i+1:02d}",
                "word_count": 500 + (i * 50) % 1000
            })
        
        # 模拟AI辅助比例
        ai_assistance_ratio = 0.35  # 35%的AI辅助
        
        # 模拟一致性评分
        consistency_score = 8.5  # 8.5/10
        
        return jsonify({
            "success": True,
            "daily_word_count": daily_word_count,
            "ai_assistance_ratio": ai_assistance_ratio,
            "consistency_score": consistency_score
        })
        
    except Exception as e:
        logger.error(f"获取写作分析数据失败: {str(e)}")
        return jsonify({
            "success": False,
            "message": f"获取写作分析数据失败: {str(e)}"
        }), 500

@app.route('/api/assess-content-quality', methods=['POST'])
@rate_limit
def assess_content_quality():
    try:
        data = request.json
        
        # 输入验证
        if not data:
            return jsonify({
                "success": False,
                "message": "请求体不能为空"
            }), 400
        
        content = data.get('content', '')
        criteria = data.get('criteria', ["连贯性", "创新性", "情感表达", "文笔质量"])
        
        # 验证必要参数
        if not content:
            return jsonify({
                "success": False,
                "message": "缺少必要的content参数"
            }), 400
        
        # 记录日志
        logger.info("内容质量评估")
        
        assessment = {}
        
        # 对每个评估标准调用AI API
        for criterion in criteria:
            headers = {
                'Content-Type': 'application/json',
                'x-goog-api-key': GEMINI_API_KEY
            }
            
            prompt = f"""
            评估以下内容的{criterion}，给出1-10分的评分和简短评语：
            
            内容：
            {content}
            """
            
            payload = {
                "contents": [
                    {
                        "parts": [
                            {
                                "text": prompt
                            }
                        ]
                    }
                ]
            }
            
            response = requests.post(
                f'https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent',
                headers=headers,
                json=payload
            )
            
            if response.status_code == 200:
                result = response.json()
                assessment_result = result['candidates'][0]['content']['parts'][0]['text']
                assessment[criterion] = assessment_result
            else:
                assessment[criterion] = "评估失败"
        
        logger.info("内容质量评估完成")
        return jsonify({
            "success": True,
            "assessment": assessment
        })
        
    except Exception as e:
        logger.error(f"内容质量评估失败: {str(e)}")
        return jsonify({
            "success": False,
            "message": f"内容质量评估失败: {str(e)}"
        }), 500

@app.route('/api/moderate-content', methods=['POST'])
@rate_limit
def moderate_content():
    try:
        data = request.json
        
        # 输入验证
        if not data:
            return jsonify({
                "success": False,
                "message": "请求体不能为空"
            }), 400
        
        content = data.get('content', '')
        
        # 验证必要参数
        if not content:
            return jsonify({
                "success": False,
                "message": "缺少必要的content参数"
            }), 400
        
        # 记录日志
        logger.info("内容审核")
        
        # 这里应该调用实际的内容审核API
        # 为演示目的，我们使用简单的关键词过滤
        inappropriate_keywords = ['暴力', '色情', '违法']
        flagged = any(keyword in content for keyword in inappropriate_keywords)
        
        if flagged:
            logger.warning("内容包含不当元素")
            return jsonify({
                "success": False,
                "message": "内容包含不当元素"
            }), 400
        
        logger.info("内容审核通过")
        return jsonify({
            "success": True,
            "message": "内容审核通过"
        })
        
    except Exception as e:
        logger.error(f"内容审核失败: {str(e)}")
        return jsonify({
            "success": False,
            "message": f"内容审核失败: {str(e)}"
        }), 500

@app.route('/api/login', methods=['POST'])
def login():
    try:
        data = request.json
        
        # 输入验证
        if not data:
            return jsonify({
                "success": False,
                "message": "请求体不能为空"
            }), 400
        
        username = data.get('username', '')
        password = data.get('password', '')
        
        # 验证必要参数
        if not username or not password:
            return jsonify({
                "success": False,
                "message": "用户名和密码不能为空"
            }), 400
        
        # 这里应该添加实际的用户验证逻辑
        # 例如查询数据库验证用户名和密码
        # 为了演示，我们假设用户名为'admin'，密码为'password'的用户是有效的
        if username == 'admin' and password == 'password':
            # 创建访问令牌
            access_token = create_access_token(identity=username)
            return jsonify({
                "success": True,
                "access_token": access_token,
                "message": "登录成功"
            }), 200
        else:
            return jsonify({
                "success": False,
                "message": "用户名或密码错误"
            }), 401
            
    except Exception as e:
        logger.error(f"服务器错误: {str(e)}")
        return jsonify({
            "success": False,
            "message": f"服务器错误: {str(e)}"
        }), 500

if __name__ == '__main__':
    import os  # 确保导入 os 模块来读取环境变量
    port = int(os.environ.get("PORT", 5000))  # 从环境变量读取端口，默认为5000
    app.run(debug=True, host='0.0.0.0', port=port)  # 监听所有公开的 IP