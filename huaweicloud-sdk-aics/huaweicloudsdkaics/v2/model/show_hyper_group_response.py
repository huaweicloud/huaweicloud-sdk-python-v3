# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowHyperGroupResponse(SdkResponse):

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
        'name': 'str',
        'cluster_id': 'str',
        'created_at': 'datetime'
    }

    attribute_map = {
        'id': 'id',
        'name': 'name',
        'cluster_id': 'cluster_id',
        'created_at': 'created_at'
    }

    def __init__(self, id=None, name=None, cluster_id=None, created_at=None):
        r"""ShowHyperGroupResponse

        The model defined in huaweicloud sdk

        :param id: **参数解释**: 超节点组唯一标识UUID。 **取值范围**: UUID格式。 
        :type id: str
        :param name: **参数解释**: 超节点组名称。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type name: str
        :param cluster_id: **参数解释**: 超节点组所属的集群ID。 **取值范围**: UUID格式。 
        :type cluster_id: str
        :param created_at: **参数解释**: 资源或操作的创建时间。 **取值范围**: 格式为yyyy-MM-dd&#39;T&#39;HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 
        :type created_at: datetime
        """
        
        super().__init__()

        self._id = None
        self._name = None
        self._cluster_id = None
        self._created_at = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if name is not None:
            self.name = name
        if cluster_id is not None:
            self.cluster_id = cluster_id
        if created_at is not None:
            self.created_at = created_at

    @property
    def id(self):
        r"""Gets the id of this ShowHyperGroupResponse.

        **参数解释**: 超节点组唯一标识UUID。 **取值范围**: UUID格式。 

        :return: The id of this ShowHyperGroupResponse.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ShowHyperGroupResponse.

        **参数解释**: 超节点组唯一标识UUID。 **取值范围**: UUID格式。 

        :param id: The id of this ShowHyperGroupResponse.
        :type id: str
        """
        self._id = id

    @property
    def name(self):
        r"""Gets the name of this ShowHyperGroupResponse.

        **参数解释**: 超节点组名称。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The name of this ShowHyperGroupResponse.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ShowHyperGroupResponse.

        **参数解释**: 超节点组名称。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param name: The name of this ShowHyperGroupResponse.
        :type name: str
        """
        self._name = name

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ShowHyperGroupResponse.

        **参数解释**: 超节点组所属的集群ID。 **取值范围**: UUID格式。 

        :return: The cluster_id of this ShowHyperGroupResponse.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ShowHyperGroupResponse.

        **参数解释**: 超节点组所属的集群ID。 **取值范围**: UUID格式。 

        :param cluster_id: The cluster_id of this ShowHyperGroupResponse.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def created_at(self):
        r"""Gets the created_at of this ShowHyperGroupResponse.

        **参数解释**: 资源或操作的创建时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :return: The created_at of this ShowHyperGroupResponse.
        :rtype: datetime
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this ShowHyperGroupResponse.

        **参数解释**: 资源或操作的创建时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :param created_at: The created_at of this ShowHyperGroupResponse.
        :type created_at: datetime
        """
        self._created_at = created_at

    def to_dict(self):
        import warnings
        warnings.warn("ShowHyperGroupResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ShowHyperGroupResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
