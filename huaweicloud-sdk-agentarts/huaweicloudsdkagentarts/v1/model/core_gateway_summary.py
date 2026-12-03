# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreGatewaySummary:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'gateway_id': 'str',
        'name': 'str',
        'status': 'str',
        'protocol_type': 'str',
        'authorizer_type': 'str',
        'agency_name': 'str',
        'is_check_permission': 'bool',
        'gateway_urn': 'str',
        'tags': 'list[CoreGatewayTag]',
        'policy_engine': 'bool',
        'created_at': 'datetime',
        'updated_at': 'datetime'
    }

    attribute_map = {
        'gateway_id': 'gateway_id',
        'name': 'name',
        'status': 'status',
        'protocol_type': 'protocol_type',
        'authorizer_type': 'authorizer_type',
        'agency_name': 'agency_name',
        'is_check_permission': 'is_check_permission',
        'gateway_urn': 'gateway_urn',
        'tags': 'tags',
        'policy_engine': 'policy_engine',
        'created_at': 'created_at',
        'updated_at': 'updated_at'
    }

    def __init__(self, gateway_id=None, name=None, status=None, protocol_type=None, authorizer_type=None, agency_name=None, is_check_permission=None, gateway_urn=None, tags=None, policy_engine=None, created_at=None, updated_at=None):
        r"""CoreGatewaySummary

        The model defined in huaweicloud sdk

        :param gateway_id: **参数解释：** 网关的唯一标识符。 网关ID获取方式： 1. 进入AgentArts平台，在左侧导航栏选择“托管与运行 &gt; 网关”，进入网关界面。 2. 在网关列表中“网关名称/ID”处复制网关ID即可。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 
        :type gateway_id: str
        :param name: **参数解释：** 网关名称。 **取值范围：** 长度为 2-40 个字符，匹配以小写字母开头、以小写字母或数字结尾、中间可包含0到38个小写字母、数字或连字符的字符串，符合正则条件^[a-z][a-z0-9-]{0,38}[a-z0-9]$。 
        :type name: str
        :param status: **参数解释：** 网关的当前状态。 **取值范围：** - &#x60;active&#x60;: 运行中 - &#x60;inactive&#x60;: 已停用 - &#x60;creating&#x60;: 创建中 - &#x60;deleting&#x60;: 删除中 - &#x60;updating&#x60;: 更新中 - &#x60;failed&#x60;: 创建或运行失败 
        :type status: str
        :param protocol_type: **参数解释：** 网关协议类型。 **取值范围：** - &#x60;mcp&#x60;: 模型上下文协议（Model Context Protocol） 
        :type protocol_type: str
        :param authorizer_type: **参数解释：** 授权器类型。 **取值范围：** - &#x60;custom_jwt&#x60;: 使用自定义 JWT 认证（必须携带 authorizer_configuration） - &#x60;iam&#x60;: 使用 IAM 认证 - &#x60;api_key&#x60;: 使用 API 密钥认证（必须携带 authorizer_configuration） 
        :type authorizer_type: str
        :param agency_name: **参数解释：** 委托名称，用于指定网关使用的委托身份。 **取值范围：** 长度为 1-64 个字符。 
        :type agency_name: str
        :param is_check_permission: **参数解释：** 是否开启细粒度鉴权。 **取值范围：** true或者false。 
        :type is_check_permission: bool
        :param gateway_urn: **参数解释：** 网关资源的唯一资源名称（URN），用于标识网关资源的全局唯一位置。 **格式：** agentarts:{region_id}:{account_id}:gateway:{gateway_id} **取值范围：** 不涉及。 
        :type gateway_urn: str
        :param tags: **参数解释：** 资源标签列表。 **取值范围：** 数组长度为 0-20。 - 键：支持大小写字母、数字、连字符、下划线和中文字符，最大长度 36，不允许为空。 - 值：支持大小写字母、数字、连字符、下划线和中文字符，最大长度 43，可以为空。 
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreGatewayTag`]
        :param policy_engine: **参数解释：** 网关是否支持关联策略集。 **取值范围：** - &#x60;true&#x60;: 支持关联策略集 - &#x60;false&#x60;: 不支持关联策略集 
        :type policy_engine: bool
        :param created_at: **参数解释：** 网关创建时间戳。 **取值范围：** 不涉及。 
        :type created_at: datetime
        :param updated_at: **参数解释：** 网关最后更新时间戳。 **取值范围：** 不涉及。 
        :type updated_at: datetime
        """
        
        

        self._gateway_id = None
        self._name = None
        self._status = None
        self._protocol_type = None
        self._authorizer_type = None
        self._agency_name = None
        self._is_check_permission = None
        self._gateway_urn = None
        self._tags = None
        self._policy_engine = None
        self._created_at = None
        self._updated_at = None
        self.discriminator = None

        self.gateway_id = gateway_id
        self.name = name
        self.status = status
        self.protocol_type = protocol_type
        self.authorizer_type = authorizer_type
        self.agency_name = agency_name
        if is_check_permission is not None:
            self.is_check_permission = is_check_permission
        if gateway_urn is not None:
            self.gateway_urn = gateway_urn
        if tags is not None:
            self.tags = tags
        if policy_engine is not None:
            self.policy_engine = policy_engine
        self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at

    @property
    def gateway_id(self):
        r"""Gets the gateway_id of this CoreGatewaySummary.

        **参数解释：** 网关的唯一标识符。 网关ID获取方式： 1. 进入AgentArts平台，在左侧导航栏选择“托管与运行 > 网关”，进入网关界面。 2. 在网关列表中“网关名称/ID”处复制网关ID即可。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 

        :return: The gateway_id of this CoreGatewaySummary.
        :rtype: str
        """
        return self._gateway_id

    @gateway_id.setter
    def gateway_id(self, gateway_id):
        r"""Sets the gateway_id of this CoreGatewaySummary.

        **参数解释：** 网关的唯一标识符。 网关ID获取方式： 1. 进入AgentArts平台，在左侧导航栏选择“托管与运行 > 网关”，进入网关界面。 2. 在网关列表中“网关名称/ID”处复制网关ID即可。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 

        :param gateway_id: The gateway_id of this CoreGatewaySummary.
        :type gateway_id: str
        """
        self._gateway_id = gateway_id

    @property
    def name(self):
        r"""Gets the name of this CoreGatewaySummary.

        **参数解释：** 网关名称。 **取值范围：** 长度为 2-40 个字符，匹配以小写字母开头、以小写字母或数字结尾、中间可包含0到38个小写字母、数字或连字符的字符串，符合正则条件^[a-z][a-z0-9-]{0,38}[a-z0-9]$。 

        :return: The name of this CoreGatewaySummary.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CoreGatewaySummary.

        **参数解释：** 网关名称。 **取值范围：** 长度为 2-40 个字符，匹配以小写字母开头、以小写字母或数字结尾、中间可包含0到38个小写字母、数字或连字符的字符串，符合正则条件^[a-z][a-z0-9-]{0,38}[a-z0-9]$。 

        :param name: The name of this CoreGatewaySummary.
        :type name: str
        """
        self._name = name

    @property
    def status(self):
        r"""Gets the status of this CoreGatewaySummary.

        **参数解释：** 网关的当前状态。 **取值范围：** - `active`: 运行中 - `inactive`: 已停用 - `creating`: 创建中 - `deleting`: 删除中 - `updating`: 更新中 - `failed`: 创建或运行失败 

        :return: The status of this CoreGatewaySummary.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this CoreGatewaySummary.

        **参数解释：** 网关的当前状态。 **取值范围：** - `active`: 运行中 - `inactive`: 已停用 - `creating`: 创建中 - `deleting`: 删除中 - `updating`: 更新中 - `failed`: 创建或运行失败 

        :param status: The status of this CoreGatewaySummary.
        :type status: str
        """
        self._status = status

    @property
    def protocol_type(self):
        r"""Gets the protocol_type of this CoreGatewaySummary.

        **参数解释：** 网关协议类型。 **取值范围：** - `mcp`: 模型上下文协议（Model Context Protocol） 

        :return: The protocol_type of this CoreGatewaySummary.
        :rtype: str
        """
        return self._protocol_type

    @protocol_type.setter
    def protocol_type(self, protocol_type):
        r"""Sets the protocol_type of this CoreGatewaySummary.

        **参数解释：** 网关协议类型。 **取值范围：** - `mcp`: 模型上下文协议（Model Context Protocol） 

        :param protocol_type: The protocol_type of this CoreGatewaySummary.
        :type protocol_type: str
        """
        self._protocol_type = protocol_type

    @property
    def authorizer_type(self):
        r"""Gets the authorizer_type of this CoreGatewaySummary.

        **参数解释：** 授权器类型。 **取值范围：** - `custom_jwt`: 使用自定义 JWT 认证（必须携带 authorizer_configuration） - `iam`: 使用 IAM 认证 - `api_key`: 使用 API 密钥认证（必须携带 authorizer_configuration） 

        :return: The authorizer_type of this CoreGatewaySummary.
        :rtype: str
        """
        return self._authorizer_type

    @authorizer_type.setter
    def authorizer_type(self, authorizer_type):
        r"""Sets the authorizer_type of this CoreGatewaySummary.

        **参数解释：** 授权器类型。 **取值范围：** - `custom_jwt`: 使用自定义 JWT 认证（必须携带 authorizer_configuration） - `iam`: 使用 IAM 认证 - `api_key`: 使用 API 密钥认证（必须携带 authorizer_configuration） 

        :param authorizer_type: The authorizer_type of this CoreGatewaySummary.
        :type authorizer_type: str
        """
        self._authorizer_type = authorizer_type

    @property
    def agency_name(self):
        r"""Gets the agency_name of this CoreGatewaySummary.

        **参数解释：** 委托名称，用于指定网关使用的委托身份。 **取值范围：** 长度为 1-64 个字符。 

        :return: The agency_name of this CoreGatewaySummary.
        :rtype: str
        """
        return self._agency_name

    @agency_name.setter
    def agency_name(self, agency_name):
        r"""Sets the agency_name of this CoreGatewaySummary.

        **参数解释：** 委托名称，用于指定网关使用的委托身份。 **取值范围：** 长度为 1-64 个字符。 

        :param agency_name: The agency_name of this CoreGatewaySummary.
        :type agency_name: str
        """
        self._agency_name = agency_name

    @property
    def is_check_permission(self):
        r"""Gets the is_check_permission of this CoreGatewaySummary.

        **参数解释：** 是否开启细粒度鉴权。 **取值范围：** true或者false。 

        :return: The is_check_permission of this CoreGatewaySummary.
        :rtype: bool
        """
        return self._is_check_permission

    @is_check_permission.setter
    def is_check_permission(self, is_check_permission):
        r"""Sets the is_check_permission of this CoreGatewaySummary.

        **参数解释：** 是否开启细粒度鉴权。 **取值范围：** true或者false。 

        :param is_check_permission: The is_check_permission of this CoreGatewaySummary.
        :type is_check_permission: bool
        """
        self._is_check_permission = is_check_permission

    @property
    def gateway_urn(self):
        r"""Gets the gateway_urn of this CoreGatewaySummary.

        **参数解释：** 网关资源的唯一资源名称（URN），用于标识网关资源的全局唯一位置。 **格式：** agentarts:{region_id}:{account_id}:gateway:{gateway_id} **取值范围：** 不涉及。 

        :return: The gateway_urn of this CoreGatewaySummary.
        :rtype: str
        """
        return self._gateway_urn

    @gateway_urn.setter
    def gateway_urn(self, gateway_urn):
        r"""Sets the gateway_urn of this CoreGatewaySummary.

        **参数解释：** 网关资源的唯一资源名称（URN），用于标识网关资源的全局唯一位置。 **格式：** agentarts:{region_id}:{account_id}:gateway:{gateway_id} **取值范围：** 不涉及。 

        :param gateway_urn: The gateway_urn of this CoreGatewaySummary.
        :type gateway_urn: str
        """
        self._gateway_urn = gateway_urn

    @property
    def tags(self):
        r"""Gets the tags of this CoreGatewaySummary.

        **参数解释：** 资源标签列表。 **取值范围：** 数组长度为 0-20。 - 键：支持大小写字母、数字、连字符、下划线和中文字符，最大长度 36，不允许为空。 - 值：支持大小写字母、数字、连字符、下划线和中文字符，最大长度 43，可以为空。 

        :return: The tags of this CoreGatewaySummary.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreGatewayTag`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this CoreGatewaySummary.

        **参数解释：** 资源标签列表。 **取值范围：** 数组长度为 0-20。 - 键：支持大小写字母、数字、连字符、下划线和中文字符，最大长度 36，不允许为空。 - 值：支持大小写字母、数字、连字符、下划线和中文字符，最大长度 43，可以为空。 

        :param tags: The tags of this CoreGatewaySummary.
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreGatewayTag`]
        """
        self._tags = tags

    @property
    def policy_engine(self):
        r"""Gets the policy_engine of this CoreGatewaySummary.

        **参数解释：** 网关是否支持关联策略集。 **取值范围：** - `true`: 支持关联策略集 - `false`: 不支持关联策略集 

        :return: The policy_engine of this CoreGatewaySummary.
        :rtype: bool
        """
        return self._policy_engine

    @policy_engine.setter
    def policy_engine(self, policy_engine):
        r"""Sets the policy_engine of this CoreGatewaySummary.

        **参数解释：** 网关是否支持关联策略集。 **取值范围：** - `true`: 支持关联策略集 - `false`: 不支持关联策略集 

        :param policy_engine: The policy_engine of this CoreGatewaySummary.
        :type policy_engine: bool
        """
        self._policy_engine = policy_engine

    @property
    def created_at(self):
        r"""Gets the created_at of this CoreGatewaySummary.

        **参数解释：** 网关创建时间戳。 **取值范围：** 不涉及。 

        :return: The created_at of this CoreGatewaySummary.
        :rtype: datetime
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this CoreGatewaySummary.

        **参数解释：** 网关创建时间戳。 **取值范围：** 不涉及。 

        :param created_at: The created_at of this CoreGatewaySummary.
        :type created_at: datetime
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this CoreGatewaySummary.

        **参数解释：** 网关最后更新时间戳。 **取值范围：** 不涉及。 

        :return: The updated_at of this CoreGatewaySummary.
        :rtype: datetime
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this CoreGatewaySummary.

        **参数解释：** 网关最后更新时间戳。 **取值范围：** 不涉及。 

        :param updated_at: The updated_at of this CoreGatewaySummary.
        :type updated_at: datetime
        """
        self._updated_at = updated_at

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
        if not isinstance(other, CoreGatewaySummary):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
