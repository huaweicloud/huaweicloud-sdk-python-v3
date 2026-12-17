# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class VolumeTypeDetail:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'volume_type': 'str',
        'az_status': 'list[dict(str, str)]'
    }

    attribute_map = {
        'volume_type': 'volume_type',
        'az_status': 'az_status'
    }

    def __init__(self, volume_type=None, az_status=None):
        r"""VolumeTypeDetail

        The model defined in huaweicloud sdk

        :param volume_type: **参数解释**：磁盘类型，与创建集群请求中 cluster_instance_info.volume_type 取值一致。 **约束限制**：不涉及。 **取值范围**：COMMON（普通IO）、HIGH（高IO）、NORMALHIGH（通用型SSD）、ULTRAHIGH（超高IO）、EXTREMEHIGH（极速型SSD）。 **默认取值**：不涉及。
        :type volume_type: str
        :param az_status: **参数解释**：该磁盘类型在本区域各可用区的售卖状态，每个元素是以可用区编码为键、售卖状态为值的对象。 **约束限制**：不涉及。数组覆盖本区域全部可用区，不支持该磁盘类型的可用区状态为 sellout。 **取值范围**：数组元素个数 1-64；值取 normal（可售）、sellout（当前不可售）。 **默认取值**：不涉及。
        :type az_status: list[dict(str, str)]
        """
        
        

        self._volume_type = None
        self._az_status = None
        self.discriminator = None

        self.volume_type = volume_type
        self.az_status = az_status

    @property
    def volume_type(self):
        r"""Gets the volume_type of this VolumeTypeDetail.

        **参数解释**：磁盘类型，与创建集群请求中 cluster_instance_info.volume_type 取值一致。 **约束限制**：不涉及。 **取值范围**：COMMON（普通IO）、HIGH（高IO）、NORMALHIGH（通用型SSD）、ULTRAHIGH（超高IO）、EXTREMEHIGH（极速型SSD）。 **默认取值**：不涉及。

        :return: The volume_type of this VolumeTypeDetail.
        :rtype: str
        """
        return self._volume_type

    @volume_type.setter
    def volume_type(self, volume_type):
        r"""Sets the volume_type of this VolumeTypeDetail.

        **参数解释**：磁盘类型，与创建集群请求中 cluster_instance_info.volume_type 取值一致。 **约束限制**：不涉及。 **取值范围**：COMMON（普通IO）、HIGH（高IO）、NORMALHIGH（通用型SSD）、ULTRAHIGH（超高IO）、EXTREMEHIGH（极速型SSD）。 **默认取值**：不涉及。

        :param volume_type: The volume_type of this VolumeTypeDetail.
        :type volume_type: str
        """
        self._volume_type = volume_type

    @property
    def az_status(self):
        r"""Gets the az_status of this VolumeTypeDetail.

        **参数解释**：该磁盘类型在本区域各可用区的售卖状态，每个元素是以可用区编码为键、售卖状态为值的对象。 **约束限制**：不涉及。数组覆盖本区域全部可用区，不支持该磁盘类型的可用区状态为 sellout。 **取值范围**：数组元素个数 1-64；值取 normal（可售）、sellout（当前不可售）。 **默认取值**：不涉及。

        :return: The az_status of this VolumeTypeDetail.
        :rtype: list[dict(str, str)]
        """
        return self._az_status

    @az_status.setter
    def az_status(self, az_status):
        r"""Sets the az_status of this VolumeTypeDetail.

        **参数解释**：该磁盘类型在本区域各可用区的售卖状态，每个元素是以可用区编码为键、售卖状态为值的对象。 **约束限制**：不涉及。数组覆盖本区域全部可用区，不支持该磁盘类型的可用区状态为 sellout。 **取值范围**：数组元素个数 1-64；值取 normal（可售）、sellout（当前不可售）。 **默认取值**：不涉及。

        :param az_status: The az_status of this VolumeTypeDetail.
        :type az_status: list[dict(str, str)]
        """
        self._az_status = az_status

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
        if not isinstance(other, VolumeTypeDetail):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
