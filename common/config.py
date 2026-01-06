# 配置信息
# - 可变化：config-default.toml
# - 默认值：config-site.toml

import os
from pathlib import Path
from typing import Any

import tomlkit


def get_profile_path(profile, config_file):
    if config_file is None:
        raise Exception("请指定配置文件")
    if not config_file.endswith(".toml"):
        raise Exception("配置文件必须以.toml为后缀")

    activate_file = config_file.replace(".toml", f"-{profile}.toml")

    current_dir = os.path.dirname(os.path.abspath(__file__))
    config_file = os.path.join(current_dir, "../conf", activate_file)
    if not os.path.exists(config_file):
        raise Exception(f"配置文件({config_file})不存在")
    return config_file


def get_config_path(config_file):
    current_dir = os.path.dirname(os.path.abspath(__file__))
    config_file = os.path.join(current_dir, "../conf", config_file)
    return config_file


class _Config:
    def __init__(self, config_file="app.toml"):
        self.config_file = config_file
        abs_config_file = get_config_path(config_file)
        if not os.path.exists(abs_config_file):
            raise Exception(f"配置文件({abs_config_file})不存在")

        with open(abs_config_file, encoding="utf-8") as f:
            content = f.read()
            self.config = tomlkit.parse(content)
            profiles = self.config.get("profiles")
            if profiles is None:
                self.activate_profile = "prod"
            elif isinstance(profiles, dict):
                self.activate_profile = profiles.get("activate")
                if self.activate_profile is None:
                    raise Exception("请指定激活的配置文件")
            else:
                raise Exception("请配置profiles")

            activate_file = get_profile_path(self.activate_profile, config_file)

            with open(activate_file, encoding="utf-8") as f:
                content = f.read()
                self.activate_config = tomlkit.parse(content)

    def _get(self, key: str) -> Any:
        # 以 . 分隔，依次获取配置
        keys = key.split(".")
        data = self.activate_config
        for k in keys:
            data = data.get(k)
            if data is None:
                data = None
                break
        if data is None:
            data = self.config
            for k in keys:
                data = self.config.get(k)
                if data is None:
                    data = None
                    raise ValueError(f"配置({key})不存在")
        return data

    def get(self, key: str, default: Any = None) -> Any:
        try:
            data = self._get(key)
        except ValueError:
            if default is None:
                raise ValueError(f"配置({key})不存在")
            return default

        if data is None:
            if default is None:
                raise ValueError(f"配置({key})不存在")
            return default
        return data

    def get_str(self, key: str, default: str | None = None) -> str:
        try:
            data = self._get(key)
        except ValueError:
            if default is None:
                raise ValueError(f"配置({key})不存在")
            return default

        if data is None:
            if default is None:
                raise ValueError(f"配置({key})不存在")
            return default
        return str(data)

    def get_int(self, key: str, default: int | None = None) -> int:
        try:
            data = self._get(key)
        except ValueError:
            if default is None:
                raise ValueError(f"配置({key})不存在")
            return default

        if data is None:
            if default is None:
                raise ValueError(f"配置({key})不存在")
            return default
        if isinstance(data, int):
            return data
        try:
            return int(data)
        except Exception as e:
            raise ValueError(f"配置({key})必须为整数") from e

    def get_bool(self, key: str, default: bool | None = None) -> bool:
        try:
            data = self._get(key)
        except ValueError:
            if default is None:
                raise ValueError(f"配置({key})不存在")
            return default

        if data is None:
            if default is None:
                raise ValueError(f"配置({key})不存在")
            return default
        if isinstance(data, bool):
            return data
        return str(data).lower() == "true"

    def get_list(self, key: str, default: list[str] | None = None) -> list[str]:
        try:
            data = self._get(key)
        except ValueError:
            if default is None:
                raise ValueError(f"配置({key})不存在")
            return default

        if data is None:
            if default is None:
                raise ValueError(f"配置({key})不存在")
            return default
        if isinstance(data, list):
            return data
        return [str(data)]

    def is_prod(self) -> bool:
        return str(self.activate_profile).lower() == "prod"

    def get_project_path(self, *args) -> Path:
        if args is None or len(args) == 0:
            return Path(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        return Path(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))).joinpath(*args)

    def get_tmp_path(self, *args) -> Path:
        tmp_path = self.get_project_path("tmp")
        if not tmp_path.exists():
            tmp_path.mkdir(parents=True)
        if args is None or len(args) == 0:
            return tmp_path
        return tmp_path.joinpath(*args)

    def get_config_path(self, *args) -> Path:
        config_path = self.get_project_path("conf")
        if not config_path.exists():
            config_path.mkdir(parents=True)
        if args is None or len(args) == 0:
            return config_path
        return config_path.joinpath(*args)

    def get_plugin_path(self) -> Path:
        return self.get_project_path("plugins")

    def host(self) -> str:
        return self.get_str("server.host")

    def port(self) -> int:
        return self.get_int("server.port")


Config = _Config("app.toml")


if __name__ == "__main__":
    print(Config.get_project_path("conf"))
