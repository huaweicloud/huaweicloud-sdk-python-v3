# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowClusterResponse(SdkResponse):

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
        'availability_zone_id': 'str',
        'description': 'str',
        'created_at': 'datetime',
        'updated_at': 'datetime'
    }

    attribute_map = {
        'id': 'id',
        'name': 'name',
        'availability_zone_id': 'availability_zone_id',
        'description': 'description',
        'created_at': 'created_at',
        'updated_at': 'updated_at'
    }

    def __init__(self, id=None, name=None, availability_zone_id=None, description=None, created_at=None, updated_at=None):
        r"""ShowClusterResponse

        The model defined in huaweicloud sdk

        :param id: **参数解释**: 集群唯一标识UUID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type id: str
        :param name: **参数解释**: 集群名称。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type name: str
        :param availability_zone_id: **参数解释**: 可用区标识。 **取值范围**: 长度1-256，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type availability_zone_id: str
        :param description: **参数解释**: 集群描述。 **约束限制**: 不涉及。 **取值范围**: 最长256字符。 **默认取值**: 不涉及。 
        :type description: str
        :param created_at: **参数解释**: 资源或操作的创建时间。 **取值范围**: 格式为yyyy-MM-dd&#39;T&#39;HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 
        :type created_at: datetime
        :param updated_at: **参数解释**: 资源或操作的更新时间。 **取值范围**: 格式为yyyy-MM-dd&#39;T&#39;HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 
        :type updated_at: datetime
        """
        
        super().__init__()

        self._id = None
        self._name = None
        self._availability_zone_id = None
        self._description = None
        self._created_at = None
        self._updated_at = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if name is not None:
            self.name = name
        if availability_zone_id is not None:
            self.availability_zone_id = availability_zone_id
        if description is not None:
            self.description = description
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at

    @property
    def id(self):
        r"""Gets the id of this ShowClusterResponse.

        **参数解释**: 集群唯一标识UUID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The id of this ShowClusterResponse.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ShowClusterResponse.

        **参数解释**: 集群唯一标识UUID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param id: The id of this ShowClusterResponse.
        :type id: str
        """
        self._id = id

    @property
    def name(self):
        r"""Gets the name of this ShowClusterResponse.

        **参数解释**: 集群名称。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The name of this ShowClusterResponse.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ShowClusterResponse.

        **参数解释**: 集群名称。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param name: The name of this ShowClusterResponse.
        :type name: str
        """
        self._name = name

    @property
    def availability_zone_id(self):
        r"""Gets the availability_zone_id of this ShowClusterResponse.

        **参数解释**: 可用区标识。 **取值范围**: 长度1-256，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The availability_zone_id of this ShowClusterResponse.
        :rtype: str
        """
        return self._availability_zone_id

    @availability_zone_id.setter
    def availability_zone_id(self, availability_zone_id):
        r"""Sets the availability_zone_id of this ShowClusterResponse.

        **参数解释**: 可用区标识。 **取值范围**: 长度1-256，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param availability_zone_id: The availability_zone_id of this ShowClusterResponse.
        :type availability_zone_id: str
        """
        self._availability_zone_id = availability_zone_id

    @property
    def description(self):
        r"""Gets the description of this ShowClusterResponse.

        **参数解释**: 集群描述。 **约束限制**: 不涉及。 **取值范围**: 最长256字符。 **默认取值**: 不涉及。 

        :return: The description of this ShowClusterResponse.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this ShowClusterResponse.

        **参数解释**: 集群描述。 **约束限制**: 不涉及。 **取值范围**: 最长256字符。 **默认取值**: 不涉及。 

        :param description: The description of this ShowClusterResponse.
        :type description: str
        """
        self._description = description

    @property
    def created_at(self):
        r"""Gets the created_at of this ShowClusterResponse.

        **参数解释**: 资源或操作的创建时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :return: The created_at of this ShowClusterResponse.
        :rtype: datetime
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this ShowClusterResponse.

        **参数解释**: 资源或操作的创建时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :param created_at: The created_at of this ShowClusterResponse.
        :type created_at: datetime
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this ShowClusterResponse.

        **参数解释**: 资源或操作的更新时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :return: The updated_at of this ShowClusterResponse.
        :rtype: datetime
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this ShowClusterResponse.

        **参数解释**: 资源或操作的更新时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :param updated_at: The updated_at of this ShowClusterResponse.
        :type updated_at: datetime
        """
        self._updated_at = updated_at

    def to_dict(self):
        import warnings
        warnings.warn("ShowClusterResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ShowClusterResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
