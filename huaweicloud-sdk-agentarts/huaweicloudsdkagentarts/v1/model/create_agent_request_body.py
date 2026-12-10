# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateAgentRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'name': 'str',
        'description': 'str',
        'environment_id': 'str',
        'agent_gateway_id': 'str',
        'model': 'list[AgentModelConfig]',
        'system_prompt': 'str',
        'allowed_tools': 'list[str]',
        'skills': 'list[AgentSkill]',
        'identity_configuration': 'CoreAgentIdentityConfiguration',
        'execution_agency_name': 'str',
        'lifecycle_config': 'CreateAgentRequestBodyLifecycleConfig',
        'observability': 'CoreAgentObservabilityConfiguration',
        'tags': 'list[CoreAgentTagItem]'
    }

    attribute_map = {
        'name': 'name',
        'description': 'description',
        'environment_id': 'environment_id',
        'agent_gateway_id': 'agent_gateway_id',
        'model': 'model',
        'system_prompt': 'system_prompt',
        'allowed_tools': 'allowed_tools',
        'skills': 'skills',
        'identity_configuration': 'identity_configuration',
        'execution_agency_name': 'execution_agency_name',
        'lifecycle_config': 'lifecycle_config',
        'observability': 'observability',
        'tags': 'tags'
    }

    def __init__(self, name=None, description=None, environment_id=None, agent_gateway_id=None, model=None, system_prompt=None, allowed_tools=None, skills=None, identity_configuration=None, execution_agency_name=None, lifecycle_config=None, observability=None, tags=None):
        r"""CreateAgentRequestBody

        The model defined in huaweicloud sdk

        :param name: **参数解释**： 智能体名称。 **约束限制**： 同一账号下名称不可重复。 **取值范围**： 长度为2-40个字符，必须以小写字母开头、以小写字母或数字结尾，只能包含小写字母、数字和中划线。 **默认取值**： 不涉及。
        :type name: str
        :param description: **参数解释**： 智能体描述信息。 **约束限制**： 不涉及。 **取值范围**： 长度为0-4096个字符。 **默认取值**： 不涉及。
        :type description: str
        :param environment_id: **参数解释**： 关联的环境ID，指定该智能体运行的环境。获取方式：通过创建环境接口返回的environment_id字段获取。 **约束限制**： 创建后可通过更新智能体接口切换，切换时要求新旧环境网络配置一致。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。
        :type environment_id: str
        :param agent_gateway_id: **参数解释**： 智能体网关的唯一ID，用于智能体的入站流量路由。获取方式：通过AgentGateway的查询网关实例列表接口获取。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。
        :type agent_gateway_id: str
        :param model: **参数解释**： 模型配置列表。 **约束限制**： - 必须配置1个模型。 **取值范围**： 不涉及。
        :type model: list[:class:`huaweicloudsdkagentarts.v1.AgentModelConfig`]
        :param system_prompt: **参数解释**： 系统提示词。 **约束限制**： 不涉及。 **取值范围**： 长度为0-32768个字符。 **默认取值**： 不涉及。
        :type system_prompt: str
        :param allowed_tools: **参数解释**： 允许智能体使用的工具列表。*表示允许所有工具，也可指定具体工具名称（如bash、write_file、read_file、glob、edit_file、list_files、grep），元素个数0-100个，每个工具名的长度为1-128个字符。 **约束限制**： 不涉及。 **取值范围**： 不涉及。 **默认取值**： 不涉及。
        :type allowed_tools: list[str]
        :param skills: **参数解释**： 技能列表，来源于我的资产。上限50个。 **约束限制**： 不涉及。 **取值范围**： 不涉及。 **默认取值**： 不涉及。
        :type skills: list[:class:`huaweicloudsdkagentarts.v1.AgentSkill`]
        :param identity_configuration: 
        :type identity_configuration: :class:`huaweicloudsdkagentarts.v1.CoreAgentIdentityConfiguration`
        :param execution_agency_name: **参数解释**： 执行委托名称（华为云IAM委托格式），运行时以此委托身份访问云资源。 **约束限制**： 不涉及。 **取值范围**： 长度为1-64个字符。 **默认取值**： 不涉及。
        :type execution_agency_name: str
        :param lifecycle_config: 
        :type lifecycle_config: :class:`huaweicloudsdkagentarts.v1.CreateAgentRequestBodyLifecycleConfig`
        :param observability: 
        :type observability: :class:`huaweicloudsdkagentarts.v1.CoreAgentObservabilityConfiguration`
        :param tags: **参数解释**： 标签列表，用于资源分类和权限控制。 **约束限制**： 最多50个标签。 **取值范围**： 不涉及。 **默认取值**： 不涉及。
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        
        

        self._name = None
        self._description = None
        self._environment_id = None
        self._agent_gateway_id = None
        self._model = None
        self._system_prompt = None
        self._allowed_tools = None
        self._skills = None
        self._identity_configuration = None
        self._execution_agency_name = None
        self._lifecycle_config = None
        self._observability = None
        self._tags = None
        self.discriminator = None

        self.name = name
        if description is not None:
            self.description = description
        self.environment_id = environment_id
        if agent_gateway_id is not None:
            self.agent_gateway_id = agent_gateway_id
        self.model = model
        if system_prompt is not None:
            self.system_prompt = system_prompt
        if allowed_tools is not None:
            self.allowed_tools = allowed_tools
        if skills is not None:
            self.skills = skills
        if identity_configuration is not None:
            self.identity_configuration = identity_configuration
        if execution_agency_name is not None:
            self.execution_agency_name = execution_agency_name
        if lifecycle_config is not None:
            self.lifecycle_config = lifecycle_config
        if observability is not None:
            self.observability = observability
        if tags is not None:
            self.tags = tags

    @property
    def name(self):
        r"""Gets the name of this CreateAgentRequestBody.

        **参数解释**： 智能体名称。 **约束限制**： 同一账号下名称不可重复。 **取值范围**： 长度为2-40个字符，必须以小写字母开头、以小写字母或数字结尾，只能包含小写字母、数字和中划线。 **默认取值**： 不涉及。

        :return: The name of this CreateAgentRequestBody.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CreateAgentRequestBody.

        **参数解释**： 智能体名称。 **约束限制**： 同一账号下名称不可重复。 **取值范围**： 长度为2-40个字符，必须以小写字母开头、以小写字母或数字结尾，只能包含小写字母、数字和中划线。 **默认取值**： 不涉及。

        :param name: The name of this CreateAgentRequestBody.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this CreateAgentRequestBody.

        **参数解释**： 智能体描述信息。 **约束限制**： 不涉及。 **取值范围**： 长度为0-4096个字符。 **默认取值**： 不涉及。

        :return: The description of this CreateAgentRequestBody.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this CreateAgentRequestBody.

        **参数解释**： 智能体描述信息。 **约束限制**： 不涉及。 **取值范围**： 长度为0-4096个字符。 **默认取值**： 不涉及。

        :param description: The description of this CreateAgentRequestBody.
        :type description: str
        """
        self._description = description

    @property
    def environment_id(self):
        r"""Gets the environment_id of this CreateAgentRequestBody.

        **参数解释**： 关联的环境ID，指定该智能体运行的环境。获取方式：通过创建环境接口返回的environment_id字段获取。 **约束限制**： 创建后可通过更新智能体接口切换，切换时要求新旧环境网络配置一致。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :return: The environment_id of this CreateAgentRequestBody.
        :rtype: str
        """
        return self._environment_id

    @environment_id.setter
    def environment_id(self, environment_id):
        r"""Sets the environment_id of this CreateAgentRequestBody.

        **参数解释**： 关联的环境ID，指定该智能体运行的环境。获取方式：通过创建环境接口返回的environment_id字段获取。 **约束限制**： 创建后可通过更新智能体接口切换，切换时要求新旧环境网络配置一致。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :param environment_id: The environment_id of this CreateAgentRequestBody.
        :type environment_id: str
        """
        self._environment_id = environment_id

    @property
    def agent_gateway_id(self):
        r"""Gets the agent_gateway_id of this CreateAgentRequestBody.

        **参数解释**： 智能体网关的唯一ID，用于智能体的入站流量路由。获取方式：通过AgentGateway的查询网关实例列表接口获取。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :return: The agent_gateway_id of this CreateAgentRequestBody.
        :rtype: str
        """
        return self._agent_gateway_id

    @agent_gateway_id.setter
    def agent_gateway_id(self, agent_gateway_id):
        r"""Sets the agent_gateway_id of this CreateAgentRequestBody.

        **参数解释**： 智能体网关的唯一ID，用于智能体的入站流量路由。获取方式：通过AgentGateway的查询网关实例列表接口获取。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :param agent_gateway_id: The agent_gateway_id of this CreateAgentRequestBody.
        :type agent_gateway_id: str
        """
        self._agent_gateway_id = agent_gateway_id

    @property
    def model(self):
        r"""Gets the model of this CreateAgentRequestBody.

        **参数解释**： 模型配置列表。 **约束限制**： - 必须配置1个模型。 **取值范围**： 不涉及。

        :return: The model of this CreateAgentRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.AgentModelConfig`]
        """
        return self._model

    @model.setter
    def model(self, model):
        r"""Sets the model of this CreateAgentRequestBody.

        **参数解释**： 模型配置列表。 **约束限制**： - 必须配置1个模型。 **取值范围**： 不涉及。

        :param model: The model of this CreateAgentRequestBody.
        :type model: list[:class:`huaweicloudsdkagentarts.v1.AgentModelConfig`]
        """
        self._model = model

    @property
    def system_prompt(self):
        r"""Gets the system_prompt of this CreateAgentRequestBody.

        **参数解释**： 系统提示词。 **约束限制**： 不涉及。 **取值范围**： 长度为0-32768个字符。 **默认取值**： 不涉及。

        :return: The system_prompt of this CreateAgentRequestBody.
        :rtype: str
        """
        return self._system_prompt

    @system_prompt.setter
    def system_prompt(self, system_prompt):
        r"""Sets the system_prompt of this CreateAgentRequestBody.

        **参数解释**： 系统提示词。 **约束限制**： 不涉及。 **取值范围**： 长度为0-32768个字符。 **默认取值**： 不涉及。

        :param system_prompt: The system_prompt of this CreateAgentRequestBody.
        :type system_prompt: str
        """
        self._system_prompt = system_prompt

    @property
    def allowed_tools(self):
        r"""Gets the allowed_tools of this CreateAgentRequestBody.

        **参数解释**： 允许智能体使用的工具列表。*表示允许所有工具，也可指定具体工具名称（如bash、write_file、read_file、glob、edit_file、list_files、grep），元素个数0-100个，每个工具名的长度为1-128个字符。 **约束限制**： 不涉及。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :return: The allowed_tools of this CreateAgentRequestBody.
        :rtype: list[str]
        """
        return self._allowed_tools

    @allowed_tools.setter
    def allowed_tools(self, allowed_tools):
        r"""Sets the allowed_tools of this CreateAgentRequestBody.

        **参数解释**： 允许智能体使用的工具列表。*表示允许所有工具，也可指定具体工具名称（如bash、write_file、read_file、glob、edit_file、list_files、grep），元素个数0-100个，每个工具名的长度为1-128个字符。 **约束限制**： 不涉及。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :param allowed_tools: The allowed_tools of this CreateAgentRequestBody.
        :type allowed_tools: list[str]
        """
        self._allowed_tools = allowed_tools

    @property
    def skills(self):
        r"""Gets the skills of this CreateAgentRequestBody.

        **参数解释**： 技能列表，来源于我的资产。上限50个。 **约束限制**： 不涉及。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :return: The skills of this CreateAgentRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.AgentSkill`]
        """
        return self._skills

    @skills.setter
    def skills(self, skills):
        r"""Sets the skills of this CreateAgentRequestBody.

        **参数解释**： 技能列表，来源于我的资产。上限50个。 **约束限制**： 不涉及。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :param skills: The skills of this CreateAgentRequestBody.
        :type skills: list[:class:`huaweicloudsdkagentarts.v1.AgentSkill`]
        """
        self._skills = skills

    @property
    def identity_configuration(self):
        r"""Gets the identity_configuration of this CreateAgentRequestBody.

        :return: The identity_configuration of this CreateAgentRequestBody.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreAgentIdentityConfiguration`
        """
        return self._identity_configuration

    @identity_configuration.setter
    def identity_configuration(self, identity_configuration):
        r"""Sets the identity_configuration of this CreateAgentRequestBody.

        :param identity_configuration: The identity_configuration of this CreateAgentRequestBody.
        :type identity_configuration: :class:`huaweicloudsdkagentarts.v1.CoreAgentIdentityConfiguration`
        """
        self._identity_configuration = identity_configuration

    @property
    def execution_agency_name(self):
        r"""Gets the execution_agency_name of this CreateAgentRequestBody.

        **参数解释**： 执行委托名称（华为云IAM委托格式），运行时以此委托身份访问云资源。 **约束限制**： 不涉及。 **取值范围**： 长度为1-64个字符。 **默认取值**： 不涉及。

        :return: The execution_agency_name of this CreateAgentRequestBody.
        :rtype: str
        """
        return self._execution_agency_name

    @execution_agency_name.setter
    def execution_agency_name(self, execution_agency_name):
        r"""Sets the execution_agency_name of this CreateAgentRequestBody.

        **参数解释**： 执行委托名称（华为云IAM委托格式），运行时以此委托身份访问云资源。 **约束限制**： 不涉及。 **取值范围**： 长度为1-64个字符。 **默认取值**： 不涉及。

        :param execution_agency_name: The execution_agency_name of this CreateAgentRequestBody.
        :type execution_agency_name: str
        """
        self._execution_agency_name = execution_agency_name

    @property
    def lifecycle_config(self):
        r"""Gets the lifecycle_config of this CreateAgentRequestBody.

        :return: The lifecycle_config of this CreateAgentRequestBody.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateAgentRequestBodyLifecycleConfig`
        """
        return self._lifecycle_config

    @lifecycle_config.setter
    def lifecycle_config(self, lifecycle_config):
        r"""Sets the lifecycle_config of this CreateAgentRequestBody.

        :param lifecycle_config: The lifecycle_config of this CreateAgentRequestBody.
        :type lifecycle_config: :class:`huaweicloudsdkagentarts.v1.CreateAgentRequestBodyLifecycleConfig`
        """
        self._lifecycle_config = lifecycle_config

    @property
    def observability(self):
        r"""Gets the observability of this CreateAgentRequestBody.

        :return: The observability of this CreateAgentRequestBody.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreAgentObservabilityConfiguration`
        """
        return self._observability

    @observability.setter
    def observability(self, observability):
        r"""Sets the observability of this CreateAgentRequestBody.

        :param observability: The observability of this CreateAgentRequestBody.
        :type observability: :class:`huaweicloudsdkagentarts.v1.CoreAgentObservabilityConfiguration`
        """
        self._observability = observability

    @property
    def tags(self):
        r"""Gets the tags of this CreateAgentRequestBody.

        **参数解释**： 标签列表，用于资源分类和权限控制。 **约束限制**： 最多50个标签。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :return: The tags of this CreateAgentRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this CreateAgentRequestBody.

        **参数解释**： 标签列表，用于资源分类和权限控制。 **约束限制**： 最多50个标签。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :param tags: The tags of this CreateAgentRequestBody.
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
        if not isinstance(other, CreateAgentRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
