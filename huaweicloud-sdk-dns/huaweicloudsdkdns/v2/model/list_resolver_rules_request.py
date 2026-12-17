# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListResolverRulesRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'domain_name': 'str',
        'name': 'str',
        'endpoint_id': 'str',
        'id': 'str',
        'limit': 'int',
        'offset': 'int',
        'marker': 'str',
        'shared_status': 'str'
    }

    attribute_map = {
        'domain_name': 'domain_name',
        'name': 'name',
        'endpoint_id': 'endpoint_id',
        'id': 'id',
        'limit': 'limit',
        'offset': 'offset',
        'marker': 'marker',
        'shared_status': 'shared_status'
    }

    def __init__(self, domain_name=None, name=None, endpoint_id=None, id=None, limit=None, offset=None, marker=None, shared_status=None):
        r"""ListResolverRulesRequest

        The model defined in huaweicloud sdk

        :param domain_name: **参数解释：** 待查询的转发规则的域名。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type domain_name: str
        :param name: **参数解释：** 待查询的转发规则的名称。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type name: str
        :param endpoint_id: **参数解释：** 终端节点ID。 获取方式：通过查询终端节点列表（ListEndpoints）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type endpoint_id: str
        :param id: **参数解释：** 转发规则ID。 获取方式：通过查询解析器转发规则列表（ListResolverRules）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type id: str
        :param limit: **参数解释：** 分页查询时配置每页返回的资源个数。 **约束限制：** 不涉及。 **取值范围：** 0~500。 **默认取值：** 500
        :type limit: int
        :param offset: **参数解释：** 分页查询起始偏移量，表示从偏移量的下一个资源开始查询。 **约束限制：** 与limit参数配合实现分页查询；当同时设置marker时，以marker为分页起始标识，offset不生效。 **取值范围：** 0~2147483647。 **默认取值：** 0
        :type offset: int
        :param marker: **参数解释：** 分页查询的起始资源ID。 获取方式：从上一页查询结果中最后一个资源的ID获取。 - 查询第一页时，设置为空。 - 查询下一页时，设置为上一页最后一条资源的ID。  **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type marker: str
        :param shared_status: **参数解释：** 查询共享状态的过滤条件，用于按资源归属筛选转发规则。 **约束限制：** - 当该参数传空或不传时，默认查询本账号创建的转发规则。 - 使用该参数可查询共享的转发规则列表或与ID（id）参数配合使用查询具体的转发规则。 - 使用该参数过滤时，仅支持以limit和marker参数进行分页查询。  **取值范围：** - sharedwithme：查询其他账号共享给本账号的转发规则。  **默认取值：** 不涉及。
        :type shared_status: str
        """
        
        

        self._domain_name = None
        self._name = None
        self._endpoint_id = None
        self._id = None
        self._limit = None
        self._offset = None
        self._marker = None
        self._shared_status = None
        self.discriminator = None

        if domain_name is not None:
            self.domain_name = domain_name
        if name is not None:
            self.name = name
        if endpoint_id is not None:
            self.endpoint_id = endpoint_id
        if id is not None:
            self.id = id
        if limit is not None:
            self.limit = limit
        if offset is not None:
            self.offset = offset
        if marker is not None:
            self.marker = marker
        if shared_status is not None:
            self.shared_status = shared_status

    @property
    def domain_name(self):
        r"""Gets the domain_name of this ListResolverRulesRequest.

        **参数解释：** 待查询的转发规则的域名。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The domain_name of this ListResolverRulesRequest.
        :rtype: str
        """
        return self._domain_name

    @domain_name.setter
    def domain_name(self, domain_name):
        r"""Sets the domain_name of this ListResolverRulesRequest.

        **参数解释：** 待查询的转发规则的域名。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param domain_name: The domain_name of this ListResolverRulesRequest.
        :type domain_name: str
        """
        self._domain_name = domain_name

    @property
    def name(self):
        r"""Gets the name of this ListResolverRulesRequest.

        **参数解释：** 待查询的转发规则的名称。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The name of this ListResolverRulesRequest.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ListResolverRulesRequest.

        **参数解释：** 待查询的转发规则的名称。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param name: The name of this ListResolverRulesRequest.
        :type name: str
        """
        self._name = name

    @property
    def endpoint_id(self):
        r"""Gets the endpoint_id of this ListResolverRulesRequest.

        **参数解释：** 终端节点ID。 获取方式：通过查询终端节点列表（ListEndpoints）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The endpoint_id of this ListResolverRulesRequest.
        :rtype: str
        """
        return self._endpoint_id

    @endpoint_id.setter
    def endpoint_id(self, endpoint_id):
        r"""Sets the endpoint_id of this ListResolverRulesRequest.

        **参数解释：** 终端节点ID。 获取方式：通过查询终端节点列表（ListEndpoints）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param endpoint_id: The endpoint_id of this ListResolverRulesRequest.
        :type endpoint_id: str
        """
        self._endpoint_id = endpoint_id

    @property
    def id(self):
        r"""Gets the id of this ListResolverRulesRequest.

        **参数解释：** 转发规则ID。 获取方式：通过查询解析器转发规则列表（ListResolverRules）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The id of this ListResolverRulesRequest.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ListResolverRulesRequest.

        **参数解释：** 转发规则ID。 获取方式：通过查询解析器转发规则列表（ListResolverRules）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param id: The id of this ListResolverRulesRequest.
        :type id: str
        """
        self._id = id

    @property
    def limit(self):
        r"""Gets the limit of this ListResolverRulesRequest.

        **参数解释：** 分页查询时配置每页返回的资源个数。 **约束限制：** 不涉及。 **取值范围：** 0~500。 **默认取值：** 500

        :return: The limit of this ListResolverRulesRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListResolverRulesRequest.

        **参数解释：** 分页查询时配置每页返回的资源个数。 **约束限制：** 不涉及。 **取值范围：** 0~500。 **默认取值：** 500

        :param limit: The limit of this ListResolverRulesRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def offset(self):
        r"""Gets the offset of this ListResolverRulesRequest.

        **参数解释：** 分页查询起始偏移量，表示从偏移量的下一个资源开始查询。 **约束限制：** 与limit参数配合实现分页查询；当同时设置marker时，以marker为分页起始标识，offset不生效。 **取值范围：** 0~2147483647。 **默认取值：** 0

        :return: The offset of this ListResolverRulesRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListResolverRulesRequest.

        **参数解释：** 分页查询起始偏移量，表示从偏移量的下一个资源开始查询。 **约束限制：** 与limit参数配合实现分页查询；当同时设置marker时，以marker为分页起始标识，offset不生效。 **取值范围：** 0~2147483647。 **默认取值：** 0

        :param offset: The offset of this ListResolverRulesRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def marker(self):
        r"""Gets the marker of this ListResolverRulesRequest.

        **参数解释：** 分页查询的起始资源ID。 获取方式：从上一页查询结果中最后一个资源的ID获取。 - 查询第一页时，设置为空。 - 查询下一页时，设置为上一页最后一条资源的ID。  **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The marker of this ListResolverRulesRequest.
        :rtype: str
        """
        return self._marker

    @marker.setter
    def marker(self, marker):
        r"""Sets the marker of this ListResolverRulesRequest.

        **参数解释：** 分页查询的起始资源ID。 获取方式：从上一页查询结果中最后一个资源的ID获取。 - 查询第一页时，设置为空。 - 查询下一页时，设置为上一页最后一条资源的ID。  **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param marker: The marker of this ListResolverRulesRequest.
        :type marker: str
        """
        self._marker = marker

    @property
    def shared_status(self):
        r"""Gets the shared_status of this ListResolverRulesRequest.

        **参数解释：** 查询共享状态的过滤条件，用于按资源归属筛选转发规则。 **约束限制：** - 当该参数传空或不传时，默认查询本账号创建的转发规则。 - 使用该参数可查询共享的转发规则列表或与ID（id）参数配合使用查询具体的转发规则。 - 使用该参数过滤时，仅支持以limit和marker参数进行分页查询。  **取值范围：** - sharedwithme：查询其他账号共享给本账号的转发规则。  **默认取值：** 不涉及。

        :return: The shared_status of this ListResolverRulesRequest.
        :rtype: str
        """
        return self._shared_status

    @shared_status.setter
    def shared_status(self, shared_status):
        r"""Sets the shared_status of this ListResolverRulesRequest.

        **参数解释：** 查询共享状态的过滤条件，用于按资源归属筛选转发规则。 **约束限制：** - 当该参数传空或不传时，默认查询本账号创建的转发规则。 - 使用该参数可查询共享的转发规则列表或与ID（id）参数配合使用查询具体的转发规则。 - 使用该参数过滤时，仅支持以limit和marker参数进行分页查询。  **取值范围：** - sharedwithme：查询其他账号共享给本账号的转发规则。  **默认取值：** 不涉及。

        :param shared_status: The shared_status of this ListResolverRulesRequest.
        :type shared_status: str
        """
        self._shared_status = shared_status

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
        if not isinstance(other, ListResolverRulesRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
