# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class AgentItem:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'agent_id': 'str',
        'name': 'str',
        'description': 'str',
        'environment_id': 'str',
        'agent_gateway_id': 'str',
        'model': 'list[AgentModelConfigResp]',
        'latest_version': 'str',
        'created_at': 'datetime',
        'updated_at': 'datetime',
        'tags': 'list[CoreAgentTagItem]'
    }

    attribute_map = {
        'agent_id': 'agent_id',
        'name': 'name',
        'description': 'description',
        'environment_id': 'environment_id',
        'agent_gateway_id': 'agent_gateway_id',
        'model': 'model',
        'latest_version': 'latest_version',
        'created_at': 'created_at',
        'updated_at': 'updated_at',
        'tags': 'tags'
    }

    def __init__(self, agent_id=None, name=None, description=None, environment_id=None, agent_gateway_id=None, model=None, latest_version=None, created_at=None, updated_at=None, tags=None):
        r"""AgentItem

        The model defined in huaweicloud sdk

        :param agent_id: **参数解释**： 智能体唯一标识。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。
        :type agent_id: str
        :param name: **参数解释**： 智能体名称。 **取值范围**： 长度为2-40个字符，必须以小写字母开头、以小写字母或数字结尾，只能包含小写字母、数字和中划线。
        :type name: str
        :param description: **参数解释**： 智能体描述信息。 **取值范围**： 长度为0-4096个字符。
        :type description: str
        :param environment_id: **参数解释**： 关联的环境ID。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。
        :type environment_id: str
        :param agent_gateway_id: **参数解释**： 智能体网关的唯一ID，用于智能体的入站流量路由。获取方式：通过查询网关实例列表接口获取。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。
        :type agent_gateway_id: str
        :param model: **参数解释**： 模型配置列表，包含模型提供商和模型的详细信息，元素个数1个。 **取值范围**： 不涉及。
        :type model: list[:class:`huaweicloudsdkagentarts.v1.AgentModelConfigResp`]
        :param latest_version: **参数解释**： 最新版本号。 **取值范围**： 匹配小写字母开头、数字结尾的版本号格式，如v1、v2。
        :type latest_version: str
        :param created_at: **参数解释**： 创建时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。例如：2024-05-20T14:30:00Z。 **取值范围**： 不涉及。
        :type created_at: datetime
        :param updated_at: **参数解释**： 更新时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。例如：2024-05-20T14:30:00Z。 **取值范围**： 不涉及。
        :type updated_at: datetime
        :param tags: **参数解释**： 智能体标签列表，用于资源分类和权限控制。 **取值范围**： 不涉及。
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        
        

        self._agent_id = None
        self._name = None
        self._description = None
        self._environment_id = None
        self._agent_gateway_id = None
        self._model = None
        self._latest_version = None
        self._created_at = None
        self._updated_at = None
        self._tags = None
        self.discriminator = None

        self.agent_id = agent_id
        self.name = name
        if description is not None:
            self.description = description
        self.environment_id = environment_id
        if agent_gateway_id is not None:
            self.agent_gateway_id = agent_gateway_id
        if model is not None:
            self.model = model
        self.latest_version = latest_version
        self.created_at = created_at
        self.updated_at = updated_at
        if tags is not None:
            self.tags = tags

    @property
    def agent_id(self):
        r"""Gets the agent_id of this AgentItem.

        **参数解释**： 智能体唯一标识。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :return: The agent_id of this AgentItem.
        :rtype: str
        """
        return self._agent_id

    @agent_id.setter
    def agent_id(self, agent_id):
        r"""Sets the agent_id of this AgentItem.

        **参数解释**： 智能体唯一标识。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :param agent_id: The agent_id of this AgentItem.
        :type agent_id: str
        """
        self._agent_id = agent_id

    @property
    def name(self):
        r"""Gets the name of this AgentItem.

        **参数解释**： 智能体名称。 **取值范围**： 长度为2-40个字符，必须以小写字母开头、以小写字母或数字结尾，只能包含小写字母、数字和中划线。

        :return: The name of this AgentItem.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this AgentItem.

        **参数解释**： 智能体名称。 **取值范围**： 长度为2-40个字符，必须以小写字母开头、以小写字母或数字结尾，只能包含小写字母、数字和中划线。

        :param name: The name of this AgentItem.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this AgentItem.

        **参数解释**： 智能体描述信息。 **取值范围**： 长度为0-4096个字符。

        :return: The description of this AgentItem.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this AgentItem.

        **参数解释**： 智能体描述信息。 **取值范围**： 长度为0-4096个字符。

        :param description: The description of this AgentItem.
        :type description: str
        """
        self._description = description

    @property
    def environment_id(self):
        r"""Gets the environment_id of this AgentItem.

        **参数解释**： 关联的环境ID。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :return: The environment_id of this AgentItem.
        :rtype: str
        """
        return self._environment_id

    @environment_id.setter
    def environment_id(self, environment_id):
        r"""Sets the environment_id of this AgentItem.

        **参数解释**： 关联的环境ID。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :param environment_id: The environment_id of this AgentItem.
        :type environment_id: str
        """
        self._environment_id = environment_id

    @property
    def agent_gateway_id(self):
        r"""Gets the agent_gateway_id of this AgentItem.

        **参数解释**： 智能体网关的唯一ID，用于智能体的入站流量路由。获取方式：通过查询网关实例列表接口获取。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :return: The agent_gateway_id of this AgentItem.
        :rtype: str
        """
        return self._agent_gateway_id

    @agent_gateway_id.setter
    def agent_gateway_id(self, agent_gateway_id):
        r"""Sets the agent_gateway_id of this AgentItem.

        **参数解释**： 智能体网关的唯一ID，用于智能体的入站流量路由。获取方式：通过查询网关实例列表接口获取。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :param agent_gateway_id: The agent_gateway_id of this AgentItem.
        :type agent_gateway_id: str
        """
        self._agent_gateway_id = agent_gateway_id

    @property
    def model(self):
        r"""Gets the model of this AgentItem.

        **参数解释**： 模型配置列表，包含模型提供商和模型的详细信息，元素个数1个。 **取值范围**： 不涉及。

        :return: The model of this AgentItem.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.AgentModelConfigResp`]
        """
        return self._model

    @model.setter
    def model(self, model):
        r"""Sets the model of this AgentItem.

        **参数解释**： 模型配置列表，包含模型提供商和模型的详细信息，元素个数1个。 **取值范围**： 不涉及。

        :param model: The model of this AgentItem.
        :type model: list[:class:`huaweicloudsdkagentarts.v1.AgentModelConfigResp`]
        """
        self._model = model

    @property
    def latest_version(self):
        r"""Gets the latest_version of this AgentItem.

        **参数解释**： 最新版本号。 **取值范围**： 匹配小写字母开头、数字结尾的版本号格式，如v1、v2。

        :return: The latest_version of this AgentItem.
        :rtype: str
        """
        return self._latest_version

    @latest_version.setter
    def latest_version(self, latest_version):
        r"""Sets the latest_version of this AgentItem.

        **参数解释**： 最新版本号。 **取值范围**： 匹配小写字母开头、数字结尾的版本号格式，如v1、v2。

        :param latest_version: The latest_version of this AgentItem.
        :type latest_version: str
        """
        self._latest_version = latest_version

    @property
    def created_at(self):
        r"""Gets the created_at of this AgentItem.

        **参数解释**： 创建时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。例如：2024-05-20T14:30:00Z。 **取值范围**： 不涉及。

        :return: The created_at of this AgentItem.
        :rtype: datetime
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this AgentItem.

        **参数解释**： 创建时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。例如：2024-05-20T14:30:00Z。 **取值范围**： 不涉及。

        :param created_at: The created_at of this AgentItem.
        :type created_at: datetime
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this AgentItem.

        **参数解释**： 更新时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。例如：2024-05-20T14:30:00Z。 **取值范围**： 不涉及。

        :return: The updated_at of this AgentItem.
        :rtype: datetime
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this AgentItem.

        **参数解释**： 更新时间，UTC时间格式，格式为YYYY-MM-DDTHH:mm:ssZ，由系统自动生成。例如：2024-05-20T14:30:00Z。 **取值范围**： 不涉及。

        :param updated_at: The updated_at of this AgentItem.
        :type updated_at: datetime
        """
        self._updated_at = updated_at

    @property
    def tags(self):
        r"""Gets the tags of this AgentItem.

        **参数解释**： 智能体标签列表，用于资源分类和权限控制。 **取值范围**： 不涉及。

        :return: The tags of this AgentItem.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this AgentItem.

        **参数解释**： 智能体标签列表，用于资源分类和权限控制。 **取值范围**： 不涉及。

        :param tags: The tags of this AgentItem.
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        self._tags = tags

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
        if not isinstance(other, AgentItem):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
