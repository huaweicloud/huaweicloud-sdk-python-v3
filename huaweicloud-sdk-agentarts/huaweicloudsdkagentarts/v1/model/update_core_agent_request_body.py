# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateCoreAgentRequestBody:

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
        'description': 'str',
        'model': 'list[CoreAgentModelConfig]',
        'system_prompt': 'str',
        'allowed_tools': 'list[str]',
        'skills': 'list[CoreAgentSkill]',
        'execution_agency_name': 'str',
        'enable_restricted_credentials': 'bool',
        'lifecycle_config': 'UpdateCoreAgentRequestBodyLifecycleConfig',
        'observability': 'CoreAgentObservabilityConfiguration',
        'tags': 'list[CoreAgentTagItem]'
    }

    attribute_map = {
        'environment_id': 'environment_id',
        'description': 'description',
        'model': 'model',
        'system_prompt': 'system_prompt',
        'allowed_tools': 'allowed_tools',
        'skills': 'skills',
        'execution_agency_name': 'execution_agency_name',
        'enable_restricted_credentials': 'enable_restricted_credentials',
        'lifecycle_config': 'lifecycle_config',
        'observability': 'observability',
        'tags': 'tags'
    }

    def __init__(self, environment_id=None, description=None, model=None, system_prompt=None, allowed_tools=None, skills=None, execution_agency_name=None, enable_restricted_credentials=None, lifecycle_config=None, observability=None, tags=None):
        r"""UpdateCoreAgentRequestBody

        The model defined in huaweicloud sdk

        :param environment_id: **参数解释**： 切换目标环境ID，指定该智能体运行的新环境。获取方式：通过创建环境接口返回的environment_id字段获取。 **约束限制**： 切换时要求新旧环境网络配置一致。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。
        :type environment_id: str
        :param description: **参数解释**： 智能体描述信息。 **约束限制**： 不涉及。 **取值范围**： 长度为0-4096个字符。 **默认取值**： 不涉及。
        :type description: str
        :param model: **参数解释**： 模型配置列表。 **约束限制**： - 必须配置1个模型。 **取值范围**： 不涉及。
        :type model: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentModelConfig`]
        :param system_prompt: **参数解释**： 系统提示词。 **约束限制**： 不涉及。 **取值范围**： 长度为0-32768个字符。 **默认取值**： 不涉及。
        :type system_prompt: str
        :param allowed_tools: **参数解释**： 允许智能体使用的工具列表。*表示允许所有工具，也可指定具体工具名称（如bash、write_file、read_file、glob、edit_file、list_files、grep），元素个数0-100个，每个工具名的长度为1-128个字符。 **约束限制**： 不涉及。 **取值范围**： 不涉及。 **默认取值**： 不涉及。
        :type allowed_tools: list[str]
        :param skills: **参数解释**： 技能列表，来源于我的资产。上限50个。 **约束限制**： 不涉及。 **取值范围**： 不涉及。 **默认取值**： 不涉及。
        :type skills: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentSkill`]
        :param execution_agency_name: **参数解释**： 执行委托名称（华为云IAM委托格式），运行时以此委托身份访问云资源。 **约束限制**： 不涉及。 **取值范围**： 长度为1-64个字符。 **默认取值**： 不涉及。
        :type execution_agency_name: str
        :param enable_restricted_credentials: **参数解释**： 凭证防盗取开关。开启后智能体运行时凭证仅限当前VPC网络环境内使用，凭证脱离绑定VPC后被下游云服务鉴权直接阻断。 **约束限制**: - 仅关联私网（VPC）出网模式的环境支持该功能；公网模式环境下传入 true 返回 400 拒绝。 **取值范围**： - true：开启凭证防盗取，凭证绑定当前VPC - false：不开启，凭证可在任意网络使用 **默认取值**: false
        :type enable_restricted_credentials: bool
        :param lifecycle_config: 
        :type lifecycle_config: :class:`huaweicloudsdkagentarts.v1.UpdateCoreAgentRequestBodyLifecycleConfig`
        :param observability: 
        :type observability: :class:`huaweicloudsdkagentarts.v1.CoreAgentObservabilityConfiguration`
        :param tags: **参数解释**： 标签列表，用于资源分类和权限控制。 **约束限制**： 最多50个标签。 **取值范围**： 不涉及。 **默认取值**： 不涉及。
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        
        

        self._environment_id = None
        self._description = None
        self._model = None
        self._system_prompt = None
        self._allowed_tools = None
        self._skills = None
        self._execution_agency_name = None
        self._enable_restricted_credentials = None
        self._lifecycle_config = None
        self._observability = None
        self._tags = None
        self.discriminator = None

        if environment_id is not None:
            self.environment_id = environment_id
        if description is not None:
            self.description = description
        if model is not None:
            self.model = model
        if system_prompt is not None:
            self.system_prompt = system_prompt
        if allowed_tools is not None:
            self.allowed_tools = allowed_tools
        if skills is not None:
            self.skills = skills
        if execution_agency_name is not None:
            self.execution_agency_name = execution_agency_name
        if enable_restricted_credentials is not None:
            self.enable_restricted_credentials = enable_restricted_credentials
        if lifecycle_config is not None:
            self.lifecycle_config = lifecycle_config
        if observability is not None:
            self.observability = observability
        if tags is not None:
            self.tags = tags

    @property
    def environment_id(self):
        r"""Gets the environment_id of this UpdateCoreAgentRequestBody.

        **参数解释**： 切换目标环境ID，指定该智能体运行的新环境。获取方式：通过创建环境接口返回的environment_id字段获取。 **约束限制**： 切换时要求新旧环境网络配置一致。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :return: The environment_id of this UpdateCoreAgentRequestBody.
        :rtype: str
        """
        return self._environment_id

    @environment_id.setter
    def environment_id(self, environment_id):
        r"""Sets the environment_id of this UpdateCoreAgentRequestBody.

        **参数解释**： 切换目标环境ID，指定该智能体运行的新环境。获取方式：通过创建环境接口返回的environment_id字段获取。 **约束限制**： 切换时要求新旧环境网络配置一致。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :param environment_id: The environment_id of this UpdateCoreAgentRequestBody.
        :type environment_id: str
        """
        self._environment_id = environment_id

    @property
    def description(self):
        r"""Gets the description of this UpdateCoreAgentRequestBody.

        **参数解释**： 智能体描述信息。 **约束限制**： 不涉及。 **取值范围**： 长度为0-4096个字符。 **默认取值**： 不涉及。

        :return: The description of this UpdateCoreAgentRequestBody.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this UpdateCoreAgentRequestBody.

        **参数解释**： 智能体描述信息。 **约束限制**： 不涉及。 **取值范围**： 长度为0-4096个字符。 **默认取值**： 不涉及。

        :param description: The description of this UpdateCoreAgentRequestBody.
        :type description: str
        """
        self._description = description

    @property
    def model(self):
        r"""Gets the model of this UpdateCoreAgentRequestBody.

        **参数解释**： 模型配置列表。 **约束限制**： - 必须配置1个模型。 **取值范围**： 不涉及。

        :return: The model of this UpdateCoreAgentRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentModelConfig`]
        """
        return self._model

    @model.setter
    def model(self, model):
        r"""Sets the model of this UpdateCoreAgentRequestBody.

        **参数解释**： 模型配置列表。 **约束限制**： - 必须配置1个模型。 **取值范围**： 不涉及。

        :param model: The model of this UpdateCoreAgentRequestBody.
        :type model: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentModelConfig`]
        """
        self._model = model

    @property
    def system_prompt(self):
        r"""Gets the system_prompt of this UpdateCoreAgentRequestBody.

        **参数解释**： 系统提示词。 **约束限制**： 不涉及。 **取值范围**： 长度为0-32768个字符。 **默认取值**： 不涉及。

        :return: The system_prompt of this UpdateCoreAgentRequestBody.
        :rtype: str
        """
        return self._system_prompt

    @system_prompt.setter
    def system_prompt(self, system_prompt):
        r"""Sets the system_prompt of this UpdateCoreAgentRequestBody.

        **参数解释**： 系统提示词。 **约束限制**： 不涉及。 **取值范围**： 长度为0-32768个字符。 **默认取值**： 不涉及。

        :param system_prompt: The system_prompt of this UpdateCoreAgentRequestBody.
        :type system_prompt: str
        """
        self._system_prompt = system_prompt

    @property
    def allowed_tools(self):
        r"""Gets the allowed_tools of this UpdateCoreAgentRequestBody.

        **参数解释**： 允许智能体使用的工具列表。*表示允许所有工具，也可指定具体工具名称（如bash、write_file、read_file、glob、edit_file、list_files、grep），元素个数0-100个，每个工具名的长度为1-128个字符。 **约束限制**： 不涉及。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :return: The allowed_tools of this UpdateCoreAgentRequestBody.
        :rtype: list[str]
        """
        return self._allowed_tools

    @allowed_tools.setter
    def allowed_tools(self, allowed_tools):
        r"""Sets the allowed_tools of this UpdateCoreAgentRequestBody.

        **参数解释**： 允许智能体使用的工具列表。*表示允许所有工具，也可指定具体工具名称（如bash、write_file、read_file、glob、edit_file、list_files、grep），元素个数0-100个，每个工具名的长度为1-128个字符。 **约束限制**： 不涉及。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :param allowed_tools: The allowed_tools of this UpdateCoreAgentRequestBody.
        :type allowed_tools: list[str]
        """
        self._allowed_tools = allowed_tools

    @property
    def skills(self):
        r"""Gets the skills of this UpdateCoreAgentRequestBody.

        **参数解释**： 技能列表，来源于我的资产。上限50个。 **约束限制**： 不涉及。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :return: The skills of this UpdateCoreAgentRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentSkill`]
        """
        return self._skills

    @skills.setter
    def skills(self, skills):
        r"""Sets the skills of this UpdateCoreAgentRequestBody.

        **参数解释**： 技能列表，来源于我的资产。上限50个。 **约束限制**： 不涉及。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :param skills: The skills of this UpdateCoreAgentRequestBody.
        :type skills: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentSkill`]
        """
        self._skills = skills

    @property
    def execution_agency_name(self):
        r"""Gets the execution_agency_name of this UpdateCoreAgentRequestBody.

        **参数解释**： 执行委托名称（华为云IAM委托格式），运行时以此委托身份访问云资源。 **约束限制**： 不涉及。 **取值范围**： 长度为1-64个字符。 **默认取值**： 不涉及。

        :return: The execution_agency_name of this UpdateCoreAgentRequestBody.
        :rtype: str
        """
        return self._execution_agency_name

    @execution_agency_name.setter
    def execution_agency_name(self, execution_agency_name):
        r"""Sets the execution_agency_name of this UpdateCoreAgentRequestBody.

        **参数解释**： 执行委托名称（华为云IAM委托格式），运行时以此委托身份访问云资源。 **约束限制**： 不涉及。 **取值范围**： 长度为1-64个字符。 **默认取值**： 不涉及。

        :param execution_agency_name: The execution_agency_name of this UpdateCoreAgentRequestBody.
        :type execution_agency_name: str
        """
        self._execution_agency_name = execution_agency_name

    @property
    def enable_restricted_credentials(self):
        r"""Gets the enable_restricted_credentials of this UpdateCoreAgentRequestBody.

        **参数解释**： 凭证防盗取开关。开启后智能体运行时凭证仅限当前VPC网络环境内使用，凭证脱离绑定VPC后被下游云服务鉴权直接阻断。 **约束限制**: - 仅关联私网（VPC）出网模式的环境支持该功能；公网模式环境下传入 true 返回 400 拒绝。 **取值范围**： - true：开启凭证防盗取，凭证绑定当前VPC - false：不开启，凭证可在任意网络使用 **默认取值**: false

        :return: The enable_restricted_credentials of this UpdateCoreAgentRequestBody.
        :rtype: bool
        """
        return self._enable_restricted_credentials

    @enable_restricted_credentials.setter
    def enable_restricted_credentials(self, enable_restricted_credentials):
        r"""Sets the enable_restricted_credentials of this UpdateCoreAgentRequestBody.

        **参数解释**： 凭证防盗取开关。开启后智能体运行时凭证仅限当前VPC网络环境内使用，凭证脱离绑定VPC后被下游云服务鉴权直接阻断。 **约束限制**: - 仅关联私网（VPC）出网模式的环境支持该功能；公网模式环境下传入 true 返回 400 拒绝。 **取值范围**： - true：开启凭证防盗取，凭证绑定当前VPC - false：不开启，凭证可在任意网络使用 **默认取值**: false

        :param enable_restricted_credentials: The enable_restricted_credentials of this UpdateCoreAgentRequestBody.
        :type enable_restricted_credentials: bool
        """
        self._enable_restricted_credentials = enable_restricted_credentials

    @property
    def lifecycle_config(self):
        r"""Gets the lifecycle_config of this UpdateCoreAgentRequestBody.

        :return: The lifecycle_config of this UpdateCoreAgentRequestBody.
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreAgentRequestBodyLifecycleConfig`
        """
        return self._lifecycle_config

    @lifecycle_config.setter
    def lifecycle_config(self, lifecycle_config):
        r"""Sets the lifecycle_config of this UpdateCoreAgentRequestBody.

        :param lifecycle_config: The lifecycle_config of this UpdateCoreAgentRequestBody.
        :type lifecycle_config: :class:`huaweicloudsdkagentarts.v1.UpdateCoreAgentRequestBodyLifecycleConfig`
        """
        self._lifecycle_config = lifecycle_config

    @property
    def observability(self):
        r"""Gets the observability of this UpdateCoreAgentRequestBody.

        :return: The observability of this UpdateCoreAgentRequestBody.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreAgentObservabilityConfiguration`
        """
        return self._observability

    @observability.setter
    def observability(self, observability):
        r"""Sets the observability of this UpdateCoreAgentRequestBody.

        :param observability: The observability of this UpdateCoreAgentRequestBody.
        :type observability: :class:`huaweicloudsdkagentarts.v1.CoreAgentObservabilityConfiguration`
        """
        self._observability = observability

    @property
    def tags(self):
        r"""Gets the tags of this UpdateCoreAgentRequestBody.

        **参数解释**： 标签列表，用于资源分类和权限控制。 **约束限制**： 最多50个标签。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :return: The tags of this UpdateCoreAgentRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this UpdateCoreAgentRequestBody.

        **参数解释**： 标签列表，用于资源分类和权限控制。 **约束限制**： 最多50个标签。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :param tags: The tags of this UpdateCoreAgentRequestBody.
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
        if not isinstance(other, UpdateCoreAgentRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
