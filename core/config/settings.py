from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    redis_url: str = "redis://localhost:6379/0"
    storage_path: str = "./storage"
    api_host: str = "0.0.0.0"
    api_port: int = 8000

    llm_base_url: str = "https://qianfan.baidubce.com/v2/coding"
    llm_api_key: str = ""
    llm_model: str = "kimi-k2.5"

    dashscope_api_key: str = ""
    vl_model: str = "qwen-vl-max"

    comfyui_url: str = "http://localhost:8188"
    qwen_vl_url: str = "http://localhost:11434/v1"
    cosyvoice_url: str = "http://localhost:50000"

    flow2api_base_url: str = "http://localhost:8090/v1"
    flow2api_api_key: str = ""

    class Config:
        env_file = ".env"


settings = Settings()
