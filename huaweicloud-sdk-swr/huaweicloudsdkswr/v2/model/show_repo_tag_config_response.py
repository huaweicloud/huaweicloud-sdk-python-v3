# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowRepoTagConfigResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'architecture': 'str',
        'config': 'ImageContainerConfig',
        'container': 'str',
        'container_config': 'ImageContainerConfig',
        'created': 'str',
        'docker_version': 'str',
        'history': 'list[ImageConfigHistory]',
        'os': 'str',
        'rootfs': 'ImageConfigRootfs'
    }

    attribute_map = {
        'architecture': 'architecture',
        'config': 'config',
        'container': 'container',
        'container_config': 'container_config',
        'created': 'created',
        'docker_version': 'docker_version',
        'history': 'history',
        'os': 'os',
        'rootfs': 'rootfs'
    }

    def __init__(self, architecture=None, config=None, container=None, container_config=None, created=None, docker_version=None, history=None, os=None, rootfs=None):
        r"""ShowRepoTagConfigResponse

        The model defined in huaweicloud sdk

        :param architecture: 镜像的CPU架构
        :type architecture: str
        :param config: 
        :type config: :class:`huaweicloudsdkswr.v2.ImageContainerConfig`
        :param container: 创建镜像的容器ID
        :type container: str
        :param container_config: 
        :type container_config: :class:`huaweicloudsdkswr.v2.ImageContainerConfig`
        :param created: 镜像的创建时间，UTC时间格式
        :type created: str
        :param docker_version: 构建镜像的Docker版本
        :type docker_version: str
        :param history: 镜像的构建历史列表
        :type history: list[:class:`huaweicloudsdkswr.v2.ImageConfigHistory`]
        :param os: 镜像的操作系统类型
        :type os: str
        :param rootfs: 
        :type rootfs: :class:`huaweicloudsdkswr.v2.ImageConfigRootfs`
        """
        
        super().__init__()

        self._architecture = None
        self._config = None
        self._container = None
        self._container_config = None
        self._created = None
        self._docker_version = None
        self._history = None
        self._os = None
        self._rootfs = None
        self.discriminator = None

        if architecture is not None:
            self.architecture = architecture
        if config is not None:
            self.config = config
        if container is not None:
            self.container = container
        if container_config is not None:
            self.container_config = container_config
        if created is not None:
            self.created = created
        if docker_version is not None:
            self.docker_version = docker_version
        if history is not None:
            self.history = history
        if os is not None:
            self.os = os
        if rootfs is not None:
            self.rootfs = rootfs

    @property
    def architecture(self):
        r"""Gets the architecture of this ShowRepoTagConfigResponse.

        镜像的CPU架构

        :return: The architecture of this ShowRepoTagConfigResponse.
        :rtype: str
        """
        return self._architecture

    @architecture.setter
    def architecture(self, architecture):
        r"""Sets the architecture of this ShowRepoTagConfigResponse.

        镜像的CPU架构

        :param architecture: The architecture of this ShowRepoTagConfigResponse.
        :type architecture: str
        """
        self._architecture = architecture

    @property
    def config(self):
        r"""Gets the config of this ShowRepoTagConfigResponse.

        :return: The config of this ShowRepoTagConfigResponse.
        :rtype: :class:`huaweicloudsdkswr.v2.ImageContainerConfig`
        """
        return self._config

    @config.setter
    def config(self, config):
        r"""Sets the config of this ShowRepoTagConfigResponse.

        :param config: The config of this ShowRepoTagConfigResponse.
        :type config: :class:`huaweicloudsdkswr.v2.ImageContainerConfig`
        """
        self._config = config

    @property
    def container(self):
        r"""Gets the container of this ShowRepoTagConfigResponse.

        创建镜像的容器ID

        :return: The container of this ShowRepoTagConfigResponse.
        :rtype: str
        """
        return self._container

    @container.setter
    def container(self, container):
        r"""Sets the container of this ShowRepoTagConfigResponse.

        创建镜像的容器ID

        :param container: The container of this ShowRepoTagConfigResponse.
        :type container: str
        """
        self._container = container

    @property
    def container_config(self):
        r"""Gets the container_config of this ShowRepoTagConfigResponse.

        :return: The container_config of this ShowRepoTagConfigResponse.
        :rtype: :class:`huaweicloudsdkswr.v2.ImageContainerConfig`
        """
        return self._container_config

    @container_config.setter
    def container_config(self, container_config):
        r"""Sets the container_config of this ShowRepoTagConfigResponse.

        :param container_config: The container_config of this ShowRepoTagConfigResponse.
        :type container_config: :class:`huaweicloudsdkswr.v2.ImageContainerConfig`
        """
        self._container_config = container_config

    @property
    def created(self):
        r"""Gets the created of this ShowRepoTagConfigResponse.

        镜像的创建时间，UTC时间格式

        :return: The created of this ShowRepoTagConfigResponse.
        :rtype: str
        """
        return self._created

    @created.setter
    def created(self, created):
        r"""Sets the created of this ShowRepoTagConfigResponse.

        镜像的创建时间，UTC时间格式

        :param created: The created of this ShowRepoTagConfigResponse.
        :type created: str
        """
        self._created = created

    @property
    def docker_version(self):
        r"""Gets the docker_version of this ShowRepoTagConfigResponse.

        构建镜像的Docker版本

        :return: The docker_version of this ShowRepoTagConfigResponse.
        :rtype: str
        """
        return self._docker_version

    @docker_version.setter
    def docker_version(self, docker_version):
        r"""Sets the docker_version of this ShowRepoTagConfigResponse.

        构建镜像的Docker版本

        :param docker_version: The docker_version of this ShowRepoTagConfigResponse.
        :type docker_version: str
        """
        self._docker_version = docker_version

    @property
    def history(self):
        r"""Gets the history of this ShowRepoTagConfigResponse.

        镜像的构建历史列表

        :return: The history of this ShowRepoTagConfigResponse.
        :rtype: list[:class:`huaweicloudsdkswr.v2.ImageConfigHistory`]
        """
        return self._history

    @history.setter
    def history(self, history):
        r"""Sets the history of this ShowRepoTagConfigResponse.

        镜像的构建历史列表

        :param history: The history of this ShowRepoTagConfigResponse.
        :type history: list[:class:`huaweicloudsdkswr.v2.ImageConfigHistory`]
        """
        self._history = history

    @property
    def os(self):
        r"""Gets the os of this ShowRepoTagConfigResponse.

        镜像的操作系统类型

        :return: The os of this ShowRepoTagConfigResponse.
        :rtype: str
        """
        return self._os

    @os.setter
    def os(self, os):
        r"""Sets the os of this ShowRepoTagConfigResponse.

        镜像的操作系统类型

        :param os: The os of this ShowRepoTagConfigResponse.
        :type os: str
        """
        self._os = os

    @property
    def rootfs(self):
        r"""Gets the rootfs of this ShowRepoTagConfigResponse.

        :return: The rootfs of this ShowRepoTagConfigResponse.
        :rtype: :class:`huaweicloudsdkswr.v2.ImageConfigRootfs`
        """
        return self._rootfs

    @rootfs.setter
    def rootfs(self, rootfs):
        r"""Sets the rootfs of this ShowRepoTagConfigResponse.

        :param rootfs: The rootfs of this ShowRepoTagConfigResponse.
        :type rootfs: :class:`huaweicloudsdkswr.v2.ImageConfigRootfs`
        """
        self._rootfs = rootfs

    def to_dict(self):
        import warnings
        warnings.warn("ShowRepoTagConfigResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ShowRepoTagConfigResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
