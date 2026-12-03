# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListScheduledEventsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'str',
        'type': 'list[str]',
        'status': 'list[str]',
        'cluster_id': 'str',
        'hypernode_id': 'list[str]',
        'limit': 'int',
        'marker': 'str',
        'node_id': 'list[str]'
    }

    attribute_map = {
        'id': 'id',
        'type': 'type',
        'status': 'status',
        'cluster_id': 'cluster_id',
        'hypernode_id': 'hypernode_id',
        'limit': 'limit',
        'marker': 'marker',
        'node_id': 'node_id'
    }

    def __init__(self, id=None, type=None, status=None, cluster_id=None, hypernode_id=None, limit=None, marker=None, node_id=None):
        r"""ListScheduledEventsRequest

        The model defined in huaweicloud sdk

        :param id: **参数解释**: 计划事件ID，可以从查询计划事件列表接口的响应中获取。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type id: str
        :param type: **参数解释**: 事件类型。 **约束限制**: 不涉及。 **取值范围**:  - redeploy：重部署 - system-maintenance：系统维护 - localdisk-recovery：本地盘换盘 - unhealthy-maintenance: 亚健康维护  **默认取值**: 不涉及。 
        :type type: list[str]
        :param status: **参数解释**: 事件状态。 **约束限制**: 不涉及。 **取值范围**:  - inquiring：待授权 - scheduled：待执行 - executing：执行中 - completed：已完成 - failed：失败 - canceled：已取消  **默认取值**: 不涉及。 
        :type status: list[str]
        :param cluster_id: **参数解释**: 集群唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type cluster_id: str
        :param hypernode_id: **参数解释**: 超节点ID，可以从查询超节点列表接口的响应中获取。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type hypernode_id: list[str]
        :param limit: **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 
        :type limit: int
        :param marker: **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type marker: str
        :param node_id: **参数解释**: 超节点下节点ID，可以从查询节点列表接口的响应中获取。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type node_id: list[str]
        """
        
        

        self._id = None
        self._type = None
        self._status = None
        self._cluster_id = None
        self._hypernode_id = None
        self._limit = None
        self._marker = None
        self._node_id = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if type is not None:
            self.type = type
        if status is not None:
            self.status = status
        if cluster_id is not None:
            self.cluster_id = cluster_id
        if hypernode_id is not None:
            self.hypernode_id = hypernode_id
        if limit is not None:
            self.limit = limit
        if marker is not None:
            self.marker = marker
        if node_id is not None:
            self.node_id = node_id

    @property
    def id(self):
        r"""Gets the id of this ListScheduledEventsRequest.

        **参数解释**: 计划事件ID，可以从查询计划事件列表接口的响应中获取。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The id of this ListScheduledEventsRequest.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ListScheduledEventsRequest.

        **参数解释**: 计划事件ID，可以从查询计划事件列表接口的响应中获取。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param id: The id of this ListScheduledEventsRequest.
        :type id: str
        """
        self._id = id

    @property
    def type(self):
        r"""Gets the type of this ListScheduledEventsRequest.

        **参数解释**: 事件类型。 **约束限制**: 不涉及。 **取值范围**:  - redeploy：重部署 - system-maintenance：系统维护 - localdisk-recovery：本地盘换盘 - unhealthy-maintenance: 亚健康维护  **默认取值**: 不涉及。 

        :return: The type of this ListScheduledEventsRequest.
        :rtype: list[str]
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this ListScheduledEventsRequest.

        **参数解释**: 事件类型。 **约束限制**: 不涉及。 **取值范围**:  - redeploy：重部署 - system-maintenance：系统维护 - localdisk-recovery：本地盘换盘 - unhealthy-maintenance: 亚健康维护  **默认取值**: 不涉及。 

        :param type: The type of this ListScheduledEventsRequest.
        :type type: list[str]
        """
        self._type = type

    @property
    def status(self):
        r"""Gets the status of this ListScheduledEventsRequest.

        **参数解释**: 事件状态。 **约束限制**: 不涉及。 **取值范围**:  - inquiring：待授权 - scheduled：待执行 - executing：执行中 - completed：已完成 - failed：失败 - canceled：已取消  **默认取值**: 不涉及。 

        :return: The status of this ListScheduledEventsRequest.
        :rtype: list[str]
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ListScheduledEventsRequest.

        **参数解释**: 事件状态。 **约束限制**: 不涉及。 **取值范围**:  - inquiring：待授权 - scheduled：待执行 - executing：执行中 - completed：已完成 - failed：失败 - canceled：已取消  **默认取值**: 不涉及。 

        :param status: The status of this ListScheduledEventsRequest.
        :type status: list[str]
        """
        self._status = status

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ListScheduledEventsRequest.

        **参数解释**: 集群唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The cluster_id of this ListScheduledEventsRequest.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ListScheduledEventsRequest.

        **参数解释**: 集群唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param cluster_id: The cluster_id of this ListScheduledEventsRequest.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def hypernode_id(self):
        r"""Gets the hypernode_id of this ListScheduledEventsRequest.

        **参数解释**: 超节点ID，可以从查询超节点列表接口的响应中获取。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The hypernode_id of this ListScheduledEventsRequest.
        :rtype: list[str]
        """
        return self._hypernode_id

    @hypernode_id.setter
    def hypernode_id(self, hypernode_id):
        r"""Sets the hypernode_id of this ListScheduledEventsRequest.

        **参数解释**: 超节点ID，可以从查询超节点列表接口的响应中获取。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param hypernode_id: The hypernode_id of this ListScheduledEventsRequest.
        :type hypernode_id: list[str]
        """
        self._hypernode_id = hypernode_id

    @property
    def limit(self):
        r"""Gets the limit of this ListScheduledEventsRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 

        :return: The limit of this ListScheduledEventsRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListScheduledEventsRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 

        :param limit: The limit of this ListScheduledEventsRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def marker(self):
        r"""Gets the marker of this ListScheduledEventsRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The marker of this ListScheduledEventsRequest.
        :rtype: str
        """
        return self._marker

    @marker.setter
    def marker(self, marker):
        r"""Sets the marker of this ListScheduledEventsRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param marker: The marker of this ListScheduledEventsRequest.
        :type marker: str
        """
        self._marker = marker

    @property
    def node_id(self):
        r"""Gets the node_id of this ListScheduledEventsRequest.

        **参数解释**: 超节点下节点ID，可以从查询节点列表接口的响应中获取。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The node_id of this ListScheduledEventsRequest.
        :rtype: list[str]
        """
        return self._node_id

    @node_id.setter
    def node_id(self, node_id):
        r"""Sets the node_id of this ListScheduledEventsRequest.

        **参数解释**: 超节点下节点ID，可以从查询节点列表接口的响应中获取。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param node_id: The node_id of this ListScheduledEventsRequest.
        :type node_id: list[str]
        """
        self._node_id = node_id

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
        if not isinstance(other, ListScheduledEventsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
