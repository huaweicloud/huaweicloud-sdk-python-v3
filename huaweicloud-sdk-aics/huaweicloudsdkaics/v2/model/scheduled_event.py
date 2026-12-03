# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ScheduledEvent:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'type': 'str',
        'cluster_id': 'str',
        'hypernode_id': 'str',
        'node_infos': 'list[ScheduledEventNodeInfo]',
        'description': 'str'
    }

    attribute_map = {
        'type': 'type',
        'cluster_id': 'cluster_id',
        'hypernode_id': 'hypernode_id',
        'node_infos': 'node_infos',
        'description': 'description'
    }

    def __init__(self, type=None, cluster_id=None, hypernode_id=None, node_infos=None, description=None):
        r"""ScheduledEvent

        The model defined in huaweicloud sdk

        :param type: **参数解释**: 事件类型。 **取值范围**:  - redeploy：重部署 - system-maintenance：系统维护 - localdisk-recovery：本地盘换盘 - unhealthy-maintenance: 亚健康维护 
        :type type: str
        :param cluster_id: **参数解释**: 集群ID，可以从查询集群列表接口的响应中获取。 **取值范围**: 不涉及。 
        :type cluster_id: str
        :param hypernode_id: **参数解释**: 超节点ID，可以从查询超节点列表接口的响应中获取。 **取值范围**: 不涉及。 
        :type hypernode_id: str
        :param node_infos: **参数解释**: 计划事件节点信息列表。 **取值范围**: 不涉及。 
        :type node_infos: list[:class:`huaweicloudsdkaics.v2.ScheduledEventNodeInfo`]
        :param description: **参数解释**: 事件描述。 **取值范围**: 1~256个字符。 
        :type description: str
        """
        
        

        self._type = None
        self._cluster_id = None
        self._hypernode_id = None
        self._node_infos = None
        self._description = None
        self.discriminator = None

        self.type = type
        if cluster_id is not None:
            self.cluster_id = cluster_id
        if hypernode_id is not None:
            self.hypernode_id = hypernode_id
        self.node_infos = node_infos
        if description is not None:
            self.description = description

    @property
    def type(self):
        r"""Gets the type of this ScheduledEvent.

        **参数解释**: 事件类型。 **取值范围**:  - redeploy：重部署 - system-maintenance：系统维护 - localdisk-recovery：本地盘换盘 - unhealthy-maintenance: 亚健康维护 

        :return: The type of this ScheduledEvent.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this ScheduledEvent.

        **参数解释**: 事件类型。 **取值范围**:  - redeploy：重部署 - system-maintenance：系统维护 - localdisk-recovery：本地盘换盘 - unhealthy-maintenance: 亚健康维护 

        :param type: The type of this ScheduledEvent.
        :type type: str
        """
        self._type = type

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ScheduledEvent.

        **参数解释**: 集群ID，可以从查询集群列表接口的响应中获取。 **取值范围**: 不涉及。 

        :return: The cluster_id of this ScheduledEvent.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ScheduledEvent.

        **参数解释**: 集群ID，可以从查询集群列表接口的响应中获取。 **取值范围**: 不涉及。 

        :param cluster_id: The cluster_id of this ScheduledEvent.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def hypernode_id(self):
        r"""Gets the hypernode_id of this ScheduledEvent.

        **参数解释**: 超节点ID，可以从查询超节点列表接口的响应中获取。 **取值范围**: 不涉及。 

        :return: The hypernode_id of this ScheduledEvent.
        :rtype: str
        """
        return self._hypernode_id

    @hypernode_id.setter
    def hypernode_id(self, hypernode_id):
        r"""Sets the hypernode_id of this ScheduledEvent.

        **参数解释**: 超节点ID，可以从查询超节点列表接口的响应中获取。 **取值范围**: 不涉及。 

        :param hypernode_id: The hypernode_id of this ScheduledEvent.
        :type hypernode_id: str
        """
        self._hypernode_id = hypernode_id

    @property
    def node_infos(self):
        r"""Gets the node_infos of this ScheduledEvent.

        **参数解释**: 计划事件节点信息列表。 **取值范围**: 不涉及。 

        :return: The node_infos of this ScheduledEvent.
        :rtype: list[:class:`huaweicloudsdkaics.v2.ScheduledEventNodeInfo`]
        """
        return self._node_infos

    @node_infos.setter
    def node_infos(self, node_infos):
        r"""Sets the node_infos of this ScheduledEvent.

        **参数解释**: 计划事件节点信息列表。 **取值范围**: 不涉及。 

        :param node_infos: The node_infos of this ScheduledEvent.
        :type node_infos: list[:class:`huaweicloudsdkaics.v2.ScheduledEventNodeInfo`]
        """
        self._node_infos = node_infos

    @property
    def description(self):
        r"""Gets the description of this ScheduledEvent.

        **参数解释**: 事件描述。 **取值范围**: 1~256个字符。 

        :return: The description of this ScheduledEvent.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this ScheduledEvent.

        **参数解释**: 事件描述。 **取值范围**: 1~256个字符。 

        :param description: The description of this ScheduledEvent.
        :type description: str
        """
        self._description = description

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
        if not isinstance(other, ScheduledEvent):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
