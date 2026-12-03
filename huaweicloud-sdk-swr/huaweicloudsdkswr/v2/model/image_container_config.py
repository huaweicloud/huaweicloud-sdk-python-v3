# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ImageContainerConfig:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'hostname': 'str',
        'domainname': 'str',
        'user': 'str',
        'attach_stdin': 'bool',
        'attach_stdout': 'bool',
        'attach_stderr': 'bool',
        'tty': 'bool',
        'open_stdin': 'bool',
        'stdin_once': 'bool',
        'env': 'list[str]',
        'cmd': 'list[str]',
        'image': 'str',
        'volumes': 'object',
        'working_dir': 'str',
        'entrypoint': 'list[str]',
        'on_build': 'list[str]',
        'labels': 'object'
    }

    attribute_map = {
        'hostname': 'Hostname',
        'domainname': 'Domainname',
        'user': 'User',
        'attach_stdin': 'AttachStdin',
        'attach_stdout': 'AttachStdout',
        'attach_stderr': 'AttachStderr',
        'tty': 'Tty',
        'open_stdin': 'OpenStdin',
        'stdin_once': 'StdinOnce',
        'env': 'Env',
        'cmd': 'Cmd',
        'image': 'Image',
        'volumes': 'Volumes',
        'working_dir': 'WorkingDir',
        'entrypoint': 'Entrypoint',
        'on_build': 'OnBuild',
        'labels': 'Labels'
    }

    def __init__(self, hostname=None, domainname=None, user=None, attach_stdin=None, attach_stdout=None, attach_stderr=None, tty=None, open_stdin=None, stdin_once=None, env=None, cmd=None, image=None, volumes=None, working_dir=None, entrypoint=None, on_build=None, labels=None):
        r"""ImageContainerConfig

        The model defined in huaweicloud sdk

        :param hostname: 容器的主机名
        :type hostname: str
        :param domainname: 容器的域名
        :type domainname: str
        :param user: 容器内运行进程的用户
        :type user: str
        :param attach_stdin: 是否绑定标准输入
        :type attach_stdin: bool
        :param attach_stdout: 是否绑定标准输出
        :type attach_stdout: bool
        :param attach_stderr: 是否绑定标准错误输出
        :type attach_stderr: bool
        :param tty: 是否分配伪终端
        :type tty: bool
        :param open_stdin: 是否保持标准输入开启
        :type open_stdin: bool
        :param stdin_once: 是否在客户端断开连接后关闭标准输入
        :type stdin_once: bool
        :param env: 容器的环境变量列表
        :type env: list[str]
        :param cmd: 容器的启动命令
        :type cmd: list[str]
        :param image: 容器引用的镜像摘要
        :type image: str
        :param volumes: 容器挂载的卷配置
        :type volumes: object
        :param working_dir: 容器的工作目录
        :type working_dir: str
        :param entrypoint: 容器的入口命令
        :type entrypoint: list[str]
        :param on_build: 镜像被作为基础镜像构建时触发的命令
        :type on_build: list[str]
        :param labels: 容器的标签
        :type labels: object
        """
        
        

        self._hostname = None
        self._domainname = None
        self._user = None
        self._attach_stdin = None
        self._attach_stdout = None
        self._attach_stderr = None
        self._tty = None
        self._open_stdin = None
        self._stdin_once = None
        self._env = None
        self._cmd = None
        self._image = None
        self._volumes = None
        self._working_dir = None
        self._entrypoint = None
        self._on_build = None
        self._labels = None
        self.discriminator = None

        if hostname is not None:
            self.hostname = hostname
        if domainname is not None:
            self.domainname = domainname
        if user is not None:
            self.user = user
        if attach_stdin is not None:
            self.attach_stdin = attach_stdin
        if attach_stdout is not None:
            self.attach_stdout = attach_stdout
        if attach_stderr is not None:
            self.attach_stderr = attach_stderr
        if tty is not None:
            self.tty = tty
        if open_stdin is not None:
            self.open_stdin = open_stdin
        if stdin_once is not None:
            self.stdin_once = stdin_once
        if env is not None:
            self.env = env
        if cmd is not None:
            self.cmd = cmd
        if image is not None:
            self.image = image
        if volumes is not None:
            self.volumes = volumes
        if working_dir is not None:
            self.working_dir = working_dir
        if entrypoint is not None:
            self.entrypoint = entrypoint
        if on_build is not None:
            self.on_build = on_build
        if labels is not None:
            self.labels = labels

    @property
    def hostname(self):
        r"""Gets the hostname of this ImageContainerConfig.

        容器的主机名

        :return: The hostname of this ImageContainerConfig.
        :rtype: str
        """
        return self._hostname

    @hostname.setter
    def hostname(self, hostname):
        r"""Sets the hostname of this ImageContainerConfig.

        容器的主机名

        :param hostname: The hostname of this ImageContainerConfig.
        :type hostname: str
        """
        self._hostname = hostname

    @property
    def domainname(self):
        r"""Gets the domainname of this ImageContainerConfig.

        容器的域名

        :return: The domainname of this ImageContainerConfig.
        :rtype: str
        """
        return self._domainname

    @domainname.setter
    def domainname(self, domainname):
        r"""Sets the domainname of this ImageContainerConfig.

        容器的域名

        :param domainname: The domainname of this ImageContainerConfig.
        :type domainname: str
        """
        self._domainname = domainname

    @property
    def user(self):
        r"""Gets the user of this ImageContainerConfig.

        容器内运行进程的用户

        :return: The user of this ImageContainerConfig.
        :rtype: str
        """
        return self._user

    @user.setter
    def user(self, user):
        r"""Sets the user of this ImageContainerConfig.

        容器内运行进程的用户

        :param user: The user of this ImageContainerConfig.
        :type user: str
        """
        self._user = user

    @property
    def attach_stdin(self):
        r"""Gets the attach_stdin of this ImageContainerConfig.

        是否绑定标准输入

        :return: The attach_stdin of this ImageContainerConfig.
        :rtype: bool
        """
        return self._attach_stdin

    @attach_stdin.setter
    def attach_stdin(self, attach_stdin):
        r"""Sets the attach_stdin of this ImageContainerConfig.

        是否绑定标准输入

        :param attach_stdin: The attach_stdin of this ImageContainerConfig.
        :type attach_stdin: bool
        """
        self._attach_stdin = attach_stdin

    @property
    def attach_stdout(self):
        r"""Gets the attach_stdout of this ImageContainerConfig.

        是否绑定标准输出

        :return: The attach_stdout of this ImageContainerConfig.
        :rtype: bool
        """
        return self._attach_stdout

    @attach_stdout.setter
    def attach_stdout(self, attach_stdout):
        r"""Sets the attach_stdout of this ImageContainerConfig.

        是否绑定标准输出

        :param attach_stdout: The attach_stdout of this ImageContainerConfig.
        :type attach_stdout: bool
        """
        self._attach_stdout = attach_stdout

    @property
    def attach_stderr(self):
        r"""Gets the attach_stderr of this ImageContainerConfig.

        是否绑定标准错误输出

        :return: The attach_stderr of this ImageContainerConfig.
        :rtype: bool
        """
        return self._attach_stderr

    @attach_stderr.setter
    def attach_stderr(self, attach_stderr):
        r"""Sets the attach_stderr of this ImageContainerConfig.

        是否绑定标准错误输出

        :param attach_stderr: The attach_stderr of this ImageContainerConfig.
        :type attach_stderr: bool
        """
        self._attach_stderr = attach_stderr

    @property
    def tty(self):
        r"""Gets the tty of this ImageContainerConfig.

        是否分配伪终端

        :return: The tty of this ImageContainerConfig.
        :rtype: bool
        """
        return self._tty

    @tty.setter
    def tty(self, tty):
        r"""Sets the tty of this ImageContainerConfig.

        是否分配伪终端

        :param tty: The tty of this ImageContainerConfig.
        :type tty: bool
        """
        self._tty = tty

    @property
    def open_stdin(self):
        r"""Gets the open_stdin of this ImageContainerConfig.

        是否保持标准输入开启

        :return: The open_stdin of this ImageContainerConfig.
        :rtype: bool
        """
        return self._open_stdin

    @open_stdin.setter
    def open_stdin(self, open_stdin):
        r"""Sets the open_stdin of this ImageContainerConfig.

        是否保持标准输入开启

        :param open_stdin: The open_stdin of this ImageContainerConfig.
        :type open_stdin: bool
        """
        self._open_stdin = open_stdin

    @property
    def stdin_once(self):
        r"""Gets the stdin_once of this ImageContainerConfig.

        是否在客户端断开连接后关闭标准输入

        :return: The stdin_once of this ImageContainerConfig.
        :rtype: bool
        """
        return self._stdin_once

    @stdin_once.setter
    def stdin_once(self, stdin_once):
        r"""Sets the stdin_once of this ImageContainerConfig.

        是否在客户端断开连接后关闭标准输入

        :param stdin_once: The stdin_once of this ImageContainerConfig.
        :type stdin_once: bool
        """
        self._stdin_once = stdin_once

    @property
    def env(self):
        r"""Gets the env of this ImageContainerConfig.

        容器的环境变量列表

        :return: The env of this ImageContainerConfig.
        :rtype: list[str]
        """
        return self._env

    @env.setter
    def env(self, env):
        r"""Sets the env of this ImageContainerConfig.

        容器的环境变量列表

        :param env: The env of this ImageContainerConfig.
        :type env: list[str]
        """
        self._env = env

    @property
    def cmd(self):
        r"""Gets the cmd of this ImageContainerConfig.

        容器的启动命令

        :return: The cmd of this ImageContainerConfig.
        :rtype: list[str]
        """
        return self._cmd

    @cmd.setter
    def cmd(self, cmd):
        r"""Sets the cmd of this ImageContainerConfig.

        容器的启动命令

        :param cmd: The cmd of this ImageContainerConfig.
        :type cmd: list[str]
        """
        self._cmd = cmd

    @property
    def image(self):
        r"""Gets the image of this ImageContainerConfig.

        容器引用的镜像摘要

        :return: The image of this ImageContainerConfig.
        :rtype: str
        """
        return self._image

    @image.setter
    def image(self, image):
        r"""Sets the image of this ImageContainerConfig.

        容器引用的镜像摘要

        :param image: The image of this ImageContainerConfig.
        :type image: str
        """
        self._image = image

    @property
    def volumes(self):
        r"""Gets the volumes of this ImageContainerConfig.

        容器挂载的卷配置

        :return: The volumes of this ImageContainerConfig.
        :rtype: object
        """
        return self._volumes

    @volumes.setter
    def volumes(self, volumes):
        r"""Sets the volumes of this ImageContainerConfig.

        容器挂载的卷配置

        :param volumes: The volumes of this ImageContainerConfig.
        :type volumes: object
        """
        self._volumes = volumes

    @property
    def working_dir(self):
        r"""Gets the working_dir of this ImageContainerConfig.

        容器的工作目录

        :return: The working_dir of this ImageContainerConfig.
        :rtype: str
        """
        return self._working_dir

    @working_dir.setter
    def working_dir(self, working_dir):
        r"""Sets the working_dir of this ImageContainerConfig.

        容器的工作目录

        :param working_dir: The working_dir of this ImageContainerConfig.
        :type working_dir: str
        """
        self._working_dir = working_dir

    @property
    def entrypoint(self):
        r"""Gets the entrypoint of this ImageContainerConfig.

        容器的入口命令

        :return: The entrypoint of this ImageContainerConfig.
        :rtype: list[str]
        """
        return self._entrypoint

    @entrypoint.setter
    def entrypoint(self, entrypoint):
        r"""Sets the entrypoint of this ImageContainerConfig.

        容器的入口命令

        :param entrypoint: The entrypoint of this ImageContainerConfig.
        :type entrypoint: list[str]
        """
        self._entrypoint = entrypoint

    @property
    def on_build(self):
        r"""Gets the on_build of this ImageContainerConfig.

        镜像被作为基础镜像构建时触发的命令

        :return: The on_build of this ImageContainerConfig.
        :rtype: list[str]
        """
        return self._on_build

    @on_build.setter
    def on_build(self, on_build):
        r"""Sets the on_build of this ImageContainerConfig.

        镜像被作为基础镜像构建时触发的命令

        :param on_build: The on_build of this ImageContainerConfig.
        :type on_build: list[str]
        """
        self._on_build = on_build

    @property
    def labels(self):
        r"""Gets the labels of this ImageContainerConfig.

        容器的标签

        :return: The labels of this ImageContainerConfig.
        :rtype: object
        """
        return self._labels

    @labels.setter
    def labels(self, labels):
        r"""Sets the labels of this ImageContainerConfig.

        容器的标签

        :param labels: The labels of this ImageContainerConfig.
        :type labels: object
        """
        self._labels = labels

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, ImageContainerConfig):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
