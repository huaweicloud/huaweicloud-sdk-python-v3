# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateCoreEnvironmentResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'environment_id': 'str',
        'name': 'str',
        'description': 'str',
        'container_image_url': 'str',
        'network_config': 'CoreEnvironmentNetworkConfig',
        'storage_config': 'CoreEnvironmentStorageConfig',
        'associated_agents': 'list[CoreEnvironmentAgentBinding]',
        'created_at': 'datetime',
        'updated_at': 'datetime',
        'tags': 'list[CoreAgentTagItem]'
    }

    attribute_map = {
        'environment_id': 'environment_id',
        'name': 'name',
        'description': 'description',
        'container_image_url': 'container_image_url',
        'network_config': 'network_config',
        'storage_config': 'storage_config',
        'associated_agents': 'associated_agents',
        'created_at': 'created_at',
        'updated_at': 'updated_at',
        'tags': 'tags'
    }

    def __init__(self, environment_id=None, name=None, description=None, container_image_url=None, network_config=None, storage_config=None, associated_agents=None, created_at=None, updated_at=None, tags=None):
        r"""UpdateCoreEnvironmentResponse

        The model defined in huaweicloud sdk

        :param environment_id: **参数解释**： 环境唯一标识，由系统自动生成。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。
        :type environment_id: str
        :param name: **参数解释**： 环境名称。 **取值范围**： 长度为2-48个字符，可包含中文、字母、数字、下划线和中划线。
        :type name: str
        :param description: **参数解释**： 环境描述信息。 **取值范围**： 长度为0-4096个字符。
        :type description: str
        :param container_image_url: **参数解释**： 自定义镜像URL，指定运行时使用的容器镜像。 **取值范围**： 长度为0-512个字符。
        :type container_image_url: str
        :param network_config: 
        :type network_config: :class:`huaweicloudsdkagentarts.v1.CoreEnvironmentNetworkConfig`
        :param storage_config: 
        :type storage_config: :class:`huaweicloudsdkagentarts.v1.CoreEnvironmentStorageConfig`
        :param associated_agents: **参数解释**： 关联到此环境的智能体列表，元素个数0-100个，列表非空时该环境禁止删除（返回409）。 **取值范围**： 不涉及。
        :type associated_agents: list[:class:`huaweicloudsdkagentarts.v1.CoreEnvironmentAgentBinding`]
        :param created_at: **参数解释**： 创建时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。 **取值范围**： 不涉及。
        :type created_at: datetime
        :param updated_at: **参数解释**： 更新时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。 **取值范围**： 不涉及。
        :type updated_at: datetime
        :param tags: **参数解释**： 环境标签列表，用于资源分类和权限控制，支持通过TMS标签系统统一管理。 **约束限制**： 最多20个用户标签，系统标签（_sys_前缀）由系统自动创建。 **取值范围**： 不涉及。 **默认取值**： 不涉及。
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        
        super().__init__()

        self._environment_id = None
        self._name = None
        self._description = None
        self._container_image_url = None
        self._network_config = None
        self._storage_config = None
        self._associated_agents = None
        self._created_at = None
        self._updated_at = None
        self._tags = None
        self.discriminator = None

        if environment_id is not None:
            self.environment_id = environment_id
        if name is not None:
            self.name = name
        if description is not None:
            self.description = description
        if container_image_url is not None:
            self.container_image_url = container_image_url
        if network_config is not None:
            self.network_config = network_config
        if storage_config is not None:
            self.storage_config = storage_config
        if associated_agents is not None:
            self.associated_agents = associated_agents
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at
        if tags is not None:
            self.tags = tags

    @property
    def environment_id(self):
        r"""Gets the environment_id of this UpdateCoreEnvironmentResponse.

        **参数解释**： 环境唯一标识，由系统自动生成。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :return: The environment_id of this UpdateCoreEnvironmentResponse.
        :rtype: str
        """
        return self._environment_id

    @environment_id.setter
    def environment_id(self, environment_id):
        r"""Sets the environment_id of this UpdateCoreEnvironmentResponse.

        **参数解释**： 环境唯一标识，由系统自动生成。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :param environment_id: The environment_id of this UpdateCoreEnvironmentResponse.
        :type environment_id: str
        """
        self._environment_id = environment_id

    @property
    def name(self):
        r"""Gets the name of this UpdateCoreEnvironmentResponse.

        **参数解释**： 环境名称。 **取值范围**： 长度为2-48个字符，可包含中文、字母、数字、下划线和中划线。

        :return: The name of this UpdateCoreEnvironmentResponse.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this UpdateCoreEnvironmentResponse.

        **参数解释**： 环境名称。 **取值范围**： 长度为2-48个字符，可包含中文、字母、数字、下划线和中划线。

        :param name: The name of this UpdateCoreEnvironmentResponse.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this UpdateCoreEnvironmentResponse.

        **参数解释**： 环境描述信息。 **取值范围**： 长度为0-4096个字符。

        :return: The description of this UpdateCoreEnvironmentResponse.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this UpdateCoreEnvironmentResponse.

        **参数解释**： 环境描述信息。 **取值范围**： 长度为0-4096个字符。

        :param description: The description of this UpdateCoreEnvironmentResponse.
        :type description: str
        """
        self._description = description

    @property
    def container_image_url(self):
        r"""Gets the container_image_url of this UpdateCoreEnvironmentResponse.

        **参数解释**： 自定义镜像URL，指定运行时使用的容器镜像。 **取值范围**： 长度为0-512个字符。

        :return: The container_image_url of this UpdateCoreEnvironmentResponse.
        :rtype: str
        """
        return self._container_image_url

    @container_image_url.setter
    def container_image_url(self, container_image_url):
        r"""Sets the container_image_url of this UpdateCoreEnvironmentResponse.

        **参数解释**： 自定义镜像URL，指定运行时使用的容器镜像。 **取值范围**： 长度为0-512个字符。

        :param container_image_url: The container_image_url of this UpdateCoreEnvironmentResponse.
        :type container_image_url: str
        """
        self._container_image_url = container_image_url

    @property
    def network_config(self):
        r"""Gets the network_config of this UpdateCoreEnvironmentResponse.

        :return: The network_config of this UpdateCoreEnvironmentResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreEnvironmentNetworkConfig`
        """
        return self._network_config

    @network_config.setter
    def network_config(self, network_config):
        r"""Sets the network_config of this UpdateCoreEnvironmentResponse.

        :param network_config: The network_config of this UpdateCoreEnvironmentResponse.
        :type network_config: :class:`huaweicloudsdkagentarts.v1.CoreEnvironmentNetworkConfig`
        """
        self._network_config = network_config

    @property
    def storage_config(self):
        r"""Gets the storage_config of this UpdateCoreEnvironmentResponse.

        :return: The storage_config of this UpdateCoreEnvironmentResponse.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreEnvironmentStorageConfig`
        """
        return self._storage_config

    @storage_config.setter
    def storage_config(self, storage_config):
        r"""Sets the storage_config of this UpdateCoreEnvironmentResponse.

        :param storage_config: The storage_config of this UpdateCoreEnvironmentResponse.
        :type storage_config: :class:`huaweicloudsdkagentarts.v1.CoreEnvironmentStorageConfig`
        """
        self._storage_config = storage_config

    @property
    def associated_agents(self):
        r"""Gets the associated_agents of this UpdateCoreEnvironmentResponse.

        **参数解释**： 关联到此环境的智能体列表，元素个数0-100个，列表非空时该环境禁止删除（返回409）。 **取值范围**： 不涉及。

        :return: The associated_agents of this UpdateCoreEnvironmentResponse.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreEnvironmentAgentBinding`]
        """
        return self._associated_agents

    @associated_agents.setter
    def associated_agents(self, associated_agents):
        r"""Sets the associated_agents of this UpdateCoreEnvironmentResponse.

        **参数解释**： 关联到此环境的智能体列表，元素个数0-100个，列表非空时该环境禁止删除（返回409）。 **取值范围**： 不涉及。

        :param associated_agents: The associated_agents of this UpdateCoreEnvironmentResponse.
        :type associated_agents: list[:class:`huaweicloudsdkagentarts.v1.CoreEnvironmentAgentBinding`]
        """
        self._associated_agents = associated_agents

    @property
    def created_at(self):
        r"""Gets the created_at of this UpdateCoreEnvironmentResponse.

        **参数解释**： 创建时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。 **取值范围**： 不涉及。

        :return: The created_at of this UpdateCoreEnvironmentResponse.
        :rtype: datetime
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this UpdateCoreEnvironmentResponse.

        **参数解释**： 创建时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。 **取值范围**： 不涉及。

        :param created_at: The created_at of this UpdateCoreEnvironmentResponse.
        :type created_at: datetime
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this UpdateCoreEnvironmentResponse.

        **参数解释**： 更新时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。 **取值范围**： 不涉及。

        :return: The updated_at of this UpdateCoreEnvironmentResponse.
        :rtype: datetime
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this UpdateCoreEnvironmentResponse.

        **参数解释**： 更新时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。 **取值范围**： 不涉及。

        :param updated_at: The updated_at of this UpdateCoreEnvironmentResponse.
        :type updated_at: datetime
        """
        self._updated_at = updated_at

    @property
    def tags(self):
        r"""Gets the tags of this UpdateCoreEnvironmentResponse.

        **参数解释**： 环境标签列表，用于资源分类和权限控制，支持通过TMS标签系统统一管理。 **约束限制**： 最多20个用户标签，系统标签（_sys_前缀）由系统自动创建。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :return: The tags of this UpdateCoreEnvironmentResponse.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this UpdateCoreEnvironmentResponse.

        **参数解释**： 环境标签列表，用于资源分类和权限控制，支持通过TMS标签系统统一管理。 **约束限制**： 最多20个用户标签，系统标签（_sys_前缀）由系统自动创建。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :param tags: The tags of this UpdateCoreEnvironmentResponse.
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        self._tags = tags

    def to_dict(self):
        import warnings
        warnings.warn("UpdateCoreEnvironmentResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, UpdateCoreEnvironmentResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
