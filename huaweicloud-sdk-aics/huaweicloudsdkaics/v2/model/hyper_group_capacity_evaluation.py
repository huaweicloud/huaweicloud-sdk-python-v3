# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class HyperGroupCapacityEvaluation:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'availability_zone_id': 'str',
        'hypernode_type': 'str',
        'hyper_group_id': 'str',
        'cluster_id': 'str',
        'is_available': 'bool'
    }

    attribute_map = {
        'availability_zone_id': 'availability_zone_id',
        'hypernode_type': 'hypernode_type',
        'hyper_group_id': 'hyper_group_id',
        'cluster_id': 'cluster_id',
        'is_available': 'is_available'
    }

    def __init__(self, availability_zone_id=None, hypernode_type=None, hyper_group_id=None, cluster_id=None, is_available=None):
        r"""HyperGroupCapacityEvaluation

        The model defined in huaweicloud sdk

        :param availability_zone_id: **参数解释**: 可用区ID。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type availability_zone_id: str
        :param hypernode_type: **参数解释**: 超节点规格。可从查询超节点类型列表接口获取。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type hypernode_type: str
        :param hyper_group_id: **参数解释**: 超节点组ID。可从查询超节点组列表接口获取。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type hyper_group_id: str
        :param cluster_id: **参数解释**: 集群ID。可从查询集群列表接口获取。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type cluster_id: str
        :param is_available: **参数解释**: 是否可购买。 **取值范围**:  - true：可购买。 - false：已售罄。 
        :type is_available: bool
        """
        
        

        self._availability_zone_id = None
        self._hypernode_type = None
        self._hyper_group_id = None
        self._cluster_id = None
        self._is_available = None
        self.discriminator = None

        if availability_zone_id is not None:
            self.availability_zone_id = availability_zone_id
        if hypernode_type is not None:
            self.hypernode_type = hypernode_type
        if hyper_group_id is not None:
            self.hyper_group_id = hyper_group_id
        if cluster_id is not None:
            self.cluster_id = cluster_id
        if is_available is not None:
            self.is_available = is_available

    @property
    def availability_zone_id(self):
        r"""Gets the availability_zone_id of this HyperGroupCapacityEvaluation.

        **参数解释**: 可用区ID。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The availability_zone_id of this HyperGroupCapacityEvaluation.
        :rtype: str
        """
        return self._availability_zone_id

    @availability_zone_id.setter
    def availability_zone_id(self, availability_zone_id):
        r"""Sets the availability_zone_id of this HyperGroupCapacityEvaluation.

        **参数解释**: 可用区ID。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param availability_zone_id: The availability_zone_id of this HyperGroupCapacityEvaluation.
        :type availability_zone_id: str
        """
        self._availability_zone_id = availability_zone_id

    @property
    def hypernode_type(self):
        r"""Gets the hypernode_type of this HyperGroupCapacityEvaluation.

        **参数解释**: 超节点规格。可从查询超节点类型列表接口获取。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The hypernode_type of this HyperGroupCapacityEvaluation.
        :rtype: str
        """
        return self._hypernode_type

    @hypernode_type.setter
    def hypernode_type(self, hypernode_type):
        r"""Sets the hypernode_type of this HyperGroupCapacityEvaluation.

        **参数解释**: 超节点规格。可从查询超节点类型列表接口获取。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param hypernode_type: The hypernode_type of this HyperGroupCapacityEvaluation.
        :type hypernode_type: str
        """
        self._hypernode_type = hypernode_type

    @property
    def hyper_group_id(self):
        r"""Gets the hyper_group_id of this HyperGroupCapacityEvaluation.

        **参数解释**: 超节点组ID。可从查询超节点组列表接口获取。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The hyper_group_id of this HyperGroupCapacityEvaluation.
        :rtype: str
        """
        return self._hyper_group_id

    @hyper_group_id.setter
    def hyper_group_id(self, hyper_group_id):
        r"""Sets the hyper_group_id of this HyperGroupCapacityEvaluation.

        **参数解释**: 超节点组ID。可从查询超节点组列表接口获取。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param hyper_group_id: The hyper_group_id of this HyperGroupCapacityEvaluation.
        :type hyper_group_id: str
        """
        self._hyper_group_id = hyper_group_id

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this HyperGroupCapacityEvaluation.

        **参数解释**: 集群ID。可从查询集群列表接口获取。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The cluster_id of this HyperGroupCapacityEvaluation.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this HyperGroupCapacityEvaluation.

        **参数解释**: 集群ID。可从查询集群列表接口获取。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param cluster_id: The cluster_id of this HyperGroupCapacityEvaluation.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def is_available(self):
        r"""Gets the is_available of this HyperGroupCapacityEvaluation.

        **参数解释**: 是否可购买。 **取值范围**:  - true：可购买。 - false：已售罄。 

        :return: The is_available of this HyperGroupCapacityEvaluation.
        :rtype: bool
        """
        return self._is_available

    @is_available.setter
    def is_available(self, is_available):
        r"""Sets the is_available of this HyperGroupCapacityEvaluation.

        **参数解释**: 是否可购买。 **取值范围**:  - true：可购买。 - false：已售罄。 

        :param is_available: The is_available of this HyperGroupCapacityEvaluation.
        :type is_available: bool
        """
        self._is_available = is_available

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
        if not isinstance(other, HyperGroupCapacityEvaluation):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
