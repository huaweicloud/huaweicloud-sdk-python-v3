# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListCoreAgentVersionsRequest:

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
        'limit': 'int',
        'offset': 'int',
        'sort': 'str'
    }

    attribute_map = {
        'agent_id': 'agent_id',
        'limit': 'limit',
        'offset': 'offset',
        'sort': 'sort'
    }

    def __init__(self, agent_id=None, limit=None, offset=None, sort=None):
        r"""ListCoreAgentVersionsRequest

        The model defined in huaweicloud sdk

        :param agent_id: **参数解释**： 智能体ID，用于唯一标识一个智能体实例。获取方式：通过创建智能体接口返回的agent_id字段获取，或通过查询智能体列表接口获取，具体参见[查询智能体列表](ListCoreAgents.xml)。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。
        :type agent_id: str
        :param limit: **参数解释**： 每页返回的记录数。 **约束限制**： 不涉及。 **取值范围**： 10-100，单位：条。 **默认取值**： 10
        :type limit: int
        :param offset: **参数解释**： 分页查询偏移量，表示从第几条记录开始查询，从1开始。 **约束限制**： 不涉及。 **取值范围**： 1-1000。 **默认取值**： 1
        :type offset: int
        :param sort: **参数解释**： 排序字段，格式为field:order。 **约束限制**： 不涉及。 **取值范围**： - created_at:asc：按创建时间升序排列。 - created_at:desc：按创建时间降序排列。 **默认取值**： created_at:desc。
        :type sort: str
        """
        
        

        self._agent_id = None
        self._limit = None
        self._offset = None
        self._sort = None
        self.discriminator = None

        self.agent_id = agent_id
        if limit is not None:
            self.limit = limit
        if offset is not None:
            self.offset = offset
        if sort is not None:
            self.sort = sort

    @property
    def agent_id(self):
        r"""Gets the agent_id of this ListCoreAgentVersionsRequest.

        **参数解释**： 智能体ID，用于唯一标识一个智能体实例。获取方式：通过创建智能体接口返回的agent_id字段获取，或通过查询智能体列表接口获取，具体参见[查询智能体列表](ListCoreAgents.xml)。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :return: The agent_id of this ListCoreAgentVersionsRequest.
        :rtype: str
        """
        return self._agent_id

    @agent_id.setter
    def agent_id(self, agent_id):
        r"""Sets the agent_id of this ListCoreAgentVersionsRequest.

        **参数解释**： 智能体ID，用于唯一标识一个智能体实例。获取方式：通过创建智能体接口返回的agent_id字段获取，或通过查询智能体列表接口获取，具体参见[查询智能体列表](ListCoreAgents.xml)。 **约束限制**： 不涉及。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :param agent_id: The agent_id of this ListCoreAgentVersionsRequest.
        :type agent_id: str
        """
        self._agent_id = agent_id

    @property
    def limit(self):
        r"""Gets the limit of this ListCoreAgentVersionsRequest.

        **参数解释**： 每页返回的记录数。 **约束限制**： 不涉及。 **取值范围**： 10-100，单位：条。 **默认取值**： 10

        :return: The limit of this ListCoreAgentVersionsRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListCoreAgentVersionsRequest.

        **参数解释**： 每页返回的记录数。 **约束限制**： 不涉及。 **取值范围**： 10-100，单位：条。 **默认取值**： 10

        :param limit: The limit of this ListCoreAgentVersionsRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def offset(self):
        r"""Gets the offset of this ListCoreAgentVersionsRequest.

        **参数解释**： 分页查询偏移量，表示从第几条记录开始查询，从1开始。 **约束限制**： 不涉及。 **取值范围**： 1-1000。 **默认取值**： 1

        :return: The offset of this ListCoreAgentVersionsRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListCoreAgentVersionsRequest.

        **参数解释**： 分页查询偏移量，表示从第几条记录开始查询，从1开始。 **约束限制**： 不涉及。 **取值范围**： 1-1000。 **默认取值**： 1

        :param offset: The offset of this ListCoreAgentVersionsRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def sort(self):
        r"""Gets the sort of this ListCoreAgentVersionsRequest.

        **参数解释**： 排序字段，格式为field:order。 **约束限制**： 不涉及。 **取值范围**： - created_at:asc：按创建时间升序排列。 - created_at:desc：按创建时间降序排列。 **默认取值**： created_at:desc。

        :return: The sort of this ListCoreAgentVersionsRequest.
        :rtype: str
        """
        return self._sort

    @sort.setter
    def sort(self, sort):
        r"""Sets the sort of this ListCoreAgentVersionsRequest.

        **参数解释**： 排序字段，格式为field:order。 **约束限制**： 不涉及。 **取值范围**： - created_at:asc：按创建时间升序排列。 - created_at:desc：按创建时间降序排列。 **默认取值**： created_at:desc。

        :param sort: The sort of this ListCoreAgentVersionsRequest.
        :type sort: str
        """
        self._sort = sort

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
        if not isinstance(other, ListCoreAgentVersionsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
