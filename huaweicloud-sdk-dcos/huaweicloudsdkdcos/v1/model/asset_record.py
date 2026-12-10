# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class AssetRecord:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'order_number': 'str',
        'order_name': 'str',
        'fault_accessories_sn': 'str',
        'new_accessories_sn': 'str',
        'device_sn': 'str',
        'handle_time': 'str',
        'create_time': 'str',
        'end_time': 'str'
    }

    attribute_map = {
        'order_number': 'order_number',
        'order_name': 'order_name',
        'fault_accessories_sn': 'fault_accessories_sn',
        'new_accessories_sn': 'new_accessories_sn',
        'device_sn': 'device_sn',
        'handle_time': 'handle_time',
        'create_time': 'create_time',
        'end_time': 'end_time'
    }

    def __init__(self, order_number=None, order_name=None, fault_accessories_sn=None, new_accessories_sn=None, device_sn=None, handle_time=None, create_time=None, end_time=None):
        r"""AssetRecord

        The model defined in huaweicloud sdk

        :param order_number: 工单号
        :type order_number: str
        :param order_name: 工单名称
        :type order_name: str
        :param fault_accessories_sn: 故障件序列号
        :type fault_accessories_sn: str
        :param new_accessories_sn: 新件序列号
        :type new_accessories_sn: str
        :param device_sn: 设备序列号
        :type device_sn: str
        :param handle_time: 处理时间
        :type handle_time: str
        :param create_time: 创建时间
        :type create_time: str
        :param end_time: 工单完成时间
        :type end_time: str
        """
        
        

        self._order_number = None
        self._order_name = None
        self._fault_accessories_sn = None
        self._new_accessories_sn = None
        self._device_sn = None
        self._handle_time = None
        self._create_time = None
        self._end_time = None
        self.discriminator = None

        if order_number is not None:
            self.order_number = order_number
        if order_name is not None:
            self.order_name = order_name
        if fault_accessories_sn is not None:
            self.fault_accessories_sn = fault_accessories_sn
        if new_accessories_sn is not None:
            self.new_accessories_sn = new_accessories_sn
        if device_sn is not None:
            self.device_sn = device_sn
        if handle_time is not None:
            self.handle_time = handle_time
        if create_time is not None:
            self.create_time = create_time
        if end_time is not None:
            self.end_time = end_time

    @property
    def order_number(self):
        r"""Gets the order_number of this AssetRecord.

        工单号

        :return: The order_number of this AssetRecord.
        :rtype: str
        """
        return self._order_number

    @order_number.setter
    def order_number(self, order_number):
        r"""Sets the order_number of this AssetRecord.

        工单号

        :param order_number: The order_number of this AssetRecord.
        :type order_number: str
        """
        self._order_number = order_number

    @property
    def order_name(self):
        r"""Gets the order_name of this AssetRecord.

        工单名称

        :return: The order_name of this AssetRecord.
        :rtype: str
        """
        return self._order_name

    @order_name.setter
    def order_name(self, order_name):
        r"""Sets the order_name of this AssetRecord.

        工单名称

        :param order_name: The order_name of this AssetRecord.
        :type order_name: str
        """
        self._order_name = order_name

    @property
    def fault_accessories_sn(self):
        r"""Gets the fault_accessories_sn of this AssetRecord.

        故障件序列号

        :return: The fault_accessories_sn of this AssetRecord.
        :rtype: str
        """
        return self._fault_accessories_sn

    @fault_accessories_sn.setter
    def fault_accessories_sn(self, fault_accessories_sn):
        r"""Sets the fault_accessories_sn of this AssetRecord.

        故障件序列号

        :param fault_accessories_sn: The fault_accessories_sn of this AssetRecord.
        :type fault_accessories_sn: str
        """
        self._fault_accessories_sn = fault_accessories_sn

    @property
    def new_accessories_sn(self):
        r"""Gets the new_accessories_sn of this AssetRecord.

        新件序列号

        :return: The new_accessories_sn of this AssetRecord.
        :rtype: str
        """
        return self._new_accessories_sn

    @new_accessories_sn.setter
    def new_accessories_sn(self, new_accessories_sn):
        r"""Sets the new_accessories_sn of this AssetRecord.

        新件序列号

        :param new_accessories_sn: The new_accessories_sn of this AssetRecord.
        :type new_accessories_sn: str
        """
        self._new_accessories_sn = new_accessories_sn

    @property
    def device_sn(self):
        r"""Gets the device_sn of this AssetRecord.

        设备序列号

        :return: The device_sn of this AssetRecord.
        :rtype: str
        """
        return self._device_sn

    @device_sn.setter
    def device_sn(self, device_sn):
        r"""Sets the device_sn of this AssetRecord.

        设备序列号

        :param device_sn: The device_sn of this AssetRecord.
        :type device_sn: str
        """
        self._device_sn = device_sn

    @property
    def handle_time(self):
        r"""Gets the handle_time of this AssetRecord.

        处理时间

        :return: The handle_time of this AssetRecord.
        :rtype: str
        """
        return self._handle_time

    @handle_time.setter
    def handle_time(self, handle_time):
        r"""Sets the handle_time of this AssetRecord.

        处理时间

        :param handle_time: The handle_time of this AssetRecord.
        :type handle_time: str
        """
        self._handle_time = handle_time

    @property
    def create_time(self):
        r"""Gets the create_time of this AssetRecord.

        创建时间

        :return: The create_time of this AssetRecord.
        :rtype: str
        """
        return self._create_time

    @create_time.setter
    def create_time(self, create_time):
        r"""Sets the create_time of this AssetRecord.

        创建时间

        :param create_time: The create_time of this AssetRecord.
        :type create_time: str
        """
        self._create_time = create_time

    @property
    def end_time(self):
        r"""Gets the end_time of this AssetRecord.

        工单完成时间

        :return: The end_time of this AssetRecord.
        :rtype: str
        """
        return self._end_time

    @end_time.setter
    def end_time(self, end_time):
        r"""Sets the end_time of this AssetRecord.

        工单完成时间

        :param end_time: The end_time of this AssetRecord.
        :type end_time: str
        """
        self._end_time = end_time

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
        if not isinstance(other, AssetRecord):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
