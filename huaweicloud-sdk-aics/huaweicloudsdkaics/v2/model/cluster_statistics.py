# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ClusterStatistics:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cluster_id': 'str',
        'hypernode_count': 'int',
        'hypernode_node_count': 'int',
        'faulty_hypernode_node_count': 'int',
        'node_count': 'int',
        'faulty_node_count': 'int'
    }

    attribute_map = {
        'cluster_id': 'cluster_id',
        'hypernode_count': 'hypernode_count',
        'hypernode_node_count': 'hypernode_node_count',
        'faulty_hypernode_node_count': 'faulty_hypernode_node_count',
        'node_count': 'node_count',
        'faulty_node_count': 'faulty_node_count'
    }

    def __init__(self, cluster_id=None, hypernode_count=None, hypernode_node_count=None, faulty_hypernode_node_count=None, node_count=None, faulty_node_count=None):
        r"""ClusterStatistics

        The model defined in huaweicloud sdk

        :param cluster_id: **参数解释**: 集群唯一标识UUID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type cluster_id: str
        :param hypernode_count: **参数解释**: 集群下的超节点数量。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type hypernode_count: int
        :param hypernode_node_count: **参数解释**: 集群下超节点包含的子节点数量。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type hypernode_node_count: int
        :param faulty_hypernode_node_count: **参数解释**: 集群下超节点包含的故障子节点数量。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type faulty_hypernode_node_count: int
        :param node_count: **参数解释**: 集群下的单计算节点数量。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type node_count: int
        :param faulty_node_count: **参数解释**: 集群下的故障单计算节点数量。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type faulty_node_count: int
        """
        
        

        self._cluster_id = None
        self._hypernode_count = None
        self._hypernode_node_count = None
        self._faulty_hypernode_node_count = None
        self._node_count = None
        self._faulty_node_count = None
        self.discriminator = None

        if cluster_id is not None:
            self.cluster_id = cluster_id
        if hypernode_count is not None:
            self.hypernode_count = hypernode_count
        if hypernode_node_count is not None:
            self.hypernode_node_count = hypernode_node_count
        if faulty_hypernode_node_count is not None:
            self.faulty_hypernode_node_count = faulty_hypernode_node_count
        if node_count is not None:
            self.node_count = node_count
        if faulty_node_count is not None:
            self.faulty_node_count = faulty_node_count

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ClusterStatistics.

        **参数解释**: 集群唯一标识UUID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The cluster_id of this ClusterStatistics.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ClusterStatistics.

        **参数解释**: 集群唯一标识UUID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param cluster_id: The cluster_id of this ClusterStatistics.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def hypernode_count(self):
        r"""Gets the hypernode_count of this ClusterStatistics.

        **参数解释**: 集群下的超节点数量。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The hypernode_count of this ClusterStatistics.
        :rtype: int
        """
        return self._hypernode_count

    @hypernode_count.setter
    def hypernode_count(self, hypernode_count):
        r"""Sets the hypernode_count of this ClusterStatistics.

        **参数解释**: 集群下的超节点数量。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param hypernode_count: The hypernode_count of this ClusterStatistics.
        :type hypernode_count: int
        """
        self._hypernode_count = hypernode_count

    @property
    def hypernode_node_count(self):
        r"""Gets the hypernode_node_count of this ClusterStatistics.

        **参数解释**: 集群下超节点包含的子节点数量。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The hypernode_node_count of this ClusterStatistics.
        :rtype: int
        """
        return self._hypernode_node_count

    @hypernode_node_count.setter
    def hypernode_node_count(self, hypernode_node_count):
        r"""Sets the hypernode_node_count of this ClusterStatistics.

        **参数解释**: 集群下超节点包含的子节点数量。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param hypernode_node_count: The hypernode_node_count of this ClusterStatistics.
        :type hypernode_node_count: int
        """
        self._hypernode_node_count = hypernode_node_count

    @property
    def faulty_hypernode_node_count(self):
        r"""Gets the faulty_hypernode_node_count of this ClusterStatistics.

        **参数解释**: 集群下超节点包含的故障子节点数量。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The faulty_hypernode_node_count of this ClusterStatistics.
        :rtype: int
        """
        return self._faulty_hypernode_node_count

    @faulty_hypernode_node_count.setter
    def faulty_hypernode_node_count(self, faulty_hypernode_node_count):
        r"""Sets the faulty_hypernode_node_count of this ClusterStatistics.

        **参数解释**: 集群下超节点包含的故障子节点数量。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param faulty_hypernode_node_count: The faulty_hypernode_node_count of this ClusterStatistics.
        :type faulty_hypernode_node_count: int
        """
        self._faulty_hypernode_node_count = faulty_hypernode_node_count

    @property
    def node_count(self):
        r"""Gets the node_count of this ClusterStatistics.

        **参数解释**: 集群下的单计算节点数量。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The node_count of this ClusterStatistics.
        :rtype: int
        """
        return self._node_count

    @node_count.setter
    def node_count(self, node_count):
        r"""Sets the node_count of this ClusterStatistics.

        **参数解释**: 集群下的单计算节点数量。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param node_count: The node_count of this ClusterStatistics.
        :type node_count: int
        """
        self._node_count = node_count

    @property
    def faulty_node_count(self):
        r"""Gets the faulty_node_count of this ClusterStatistics.

        **参数解释**: 集群下的故障单计算节点数量。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The faulty_node_count of this ClusterStatistics.
        :rtype: int
        """
        return self._faulty_node_count

    @faulty_node_count.setter
    def faulty_node_count(self, faulty_node_count):
        r"""Sets the faulty_node_count of this ClusterStatistics.

        **参数解释**: 集群下的故障单计算节点数量。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param faulty_node_count: The faulty_node_count of this ClusterStatistics.
        :type faulty_node_count: int
        """
        self._faulty_node_count = faulty_node_count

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
        if not isinstance(other, ClusterStatistics):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
